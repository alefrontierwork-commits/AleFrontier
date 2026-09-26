"""Discord slash-command adapter. Default CLI is local preview, never login."""
import argparse
import asyncio
import os
from pathlib import Path
import sys

from discord_status_core import Access, TEAMS, render, snapshot


def access_from_env(env):
    try:
        return Access(int(env.get('ALEFRONTIER_DISCORD_GUILD_ID', '')),
                      int(env.get('ALEFRONTIER_DISCORD_CHANNEL_ID', '')),
                      frozenset(int(x.strip()) for x in env.get('ALEFRONTIER_DISCORD_USER_IDS', '').split(',')))
    except (ValueError, TypeError):
        raise ValueError('Set valid guild, channel and allowed user IDs locally.') from None


def create_client(access, ledger, work=None, register=False):
    import discord
    from discord import app_commands

    class RestrictedTree(app_commands.CommandTree):
        async def interaction_check(self, interaction):
            if access.allows(interaction.guild_id, interaction.channel_id, interaction.user.id):
                return True
            await interaction.response.send_message('허용된 서버·채널·사용자만 조회할 수 있습니다.', ephemeral=True)
            return False

        async def on_error(self, interaction, error):
            # Exception details can include paths or interaction tokens; never echo them.
            message = '요청 처리 중 오류가 발생했습니다. 로컬 실행 상태를 확인해 주세요.'
            if interaction.response.is_done():
                await interaction.edit_original_response(content=message)
            else:
                await interaction.response.send_message(message, ephemeral=True)
            print('Command failed: ' + type(error).__name__, file=sys.stderr)

    class StatusClient(discord.Client):
        def __init__(self):
            super().__init__(intents=discord.Intents.none(), allowed_mentions=discord.AllowedMentions.none())
            self.tree = RestrictedTree(self)
            self.watchers = {}
            self.watch_lock = asyncio.Lock()
            self.poll_seconds = 15
            self.watch_seconds = 600
            self.guild_scope = discord.Object(id=access.guild_id)

        async def setup_hook(self):
            if register:
                # Upsert only these names. Never bulk overwrite unrelated application commands.
                for command in self.tree.get_commands(guild=self.guild_scope):
                    await self.http.upsert_guild_command(self.application_id, access.guild_id,
                                                        payload=command.to_dict(self.tree))
                print('Registered 8 guild commands.')

        async def on_ready(self):
            print('AleFrontier Discord status bot connected. Ctrl+C to stop.')

        async def on_error(self, event_method, *args, **kwargs):
            print('Discord event handler failed.', file=sys.stderr)

        async def get_text(self, mode='status', team=None):
            data = await asyncio.wait_for(asyncio.to_thread(snapshot, ledger, work), timeout=5)
            return render(data, mode, team)

        async def show(self, interaction, mode='status', team=None):
            await interaction.response.defer(ephemeral=True, thinking=True)
            await interaction.edit_original_response(content=await self.get_text(mode, team),
                                                       allowed_mentions=discord.AllowedMentions.none())

        async def stop_watch(self, user):
            task = self.watchers.pop(user, None)
            if task:
                task.cancel()
                await asyncio.gather(task, return_exceptions=True)
            return task is not None

        async def observe(self, interaction, *, clock=None, sleep=asyncio.sleep):
            user = interaction.user.id
            clock = clock or asyncio.get_running_loop().time
            end = clock() + self.watch_seconds
            final_message = '관찰 종료. 다시 시작하려면 /관찰을 실행하세요.'
            try:
                while True:
                    remaining = end - clock()
                    if remaining <= 0:
                        break
                    await sleep(min(self.poll_seconds, remaining))
                    if clock() >= end:
                        break
                    text = await self.get_text()
                    await interaction.edit_original_response(
                        content=text + '\n15초 간격 관찰 중 · 최대 10분 · /중지로 종료',
                        allowed_mentions=discord.AllowedMentions.none())
            except asyncio.CancelledError:
                final_message = '관찰이 중지되었습니다. 위 내용은 마지막 조회 기록입니다.'
                raise
            except (discord.HTTPException, OSError):
                final_message = '연결 오류로 관찰이 종료되었습니다. /관찰로 다시 시작하세요.'
            finally:
                if self.watchers.get(user) is asyncio.current_task():
                    self.watchers.pop(user, None)
                try:
                    await interaction.edit_original_response(content=final_message,
                                                               allowed_mentions=discord.AllowedMentions.none())
                except discord.HTTPException:
                    pass

        async def close(self):
            for user in list(self.watchers):
                await self.stop_watch(user)
            await super().close()

    client = StatusClient()
    scope = client.guild_scope

    @client.tree.command(name='현황', description='여섯 팀의 기록된 진행 상태를 조회합니다', guild=scope)
    async def status(interaction: discord.Interaction):
        await client.show(interaction)

    @client.tree.command(name='팀', description='팀별 단계와 미완료 항목을 조회합니다', guild=scope)
    @app_commands.choices(team=[app_commands.Choice(name=name, value=key) for key, name in TEAMS.items()])
    async def team(interaction: discord.Interaction, team: app_commands.Choice[str]):
        await client.show(interaction, 'team', team.value)

    @client.tree.command(name='블로그', description='블로그 제작·검수 단계 기록을 조회합니다', guild=scope)
    async def blog(interaction: discord.Interaction):
        await client.show(interaction, 'blog')

    @client.tree.command(name='승인대기', description='초안 검토 후보와 외부 실행 대기를 구분해 조회합니다', guild=scope)
    async def approvals(interaction: discord.Interaction):
        await client.show(interaction, 'approvals')

    @client.tree.command(name='상태', description='원본 연결 상태와 갱신 시각을 조회합니다', guild=scope)
    async def health(interaction: discord.Interaction):
        await client.show(interaction, 'health')

    @client.tree.command(name='도움말', description='명령과 조회 범위를 확인합니다', guild=scope)
    async def help_command(interaction: discord.Interaction):
        await interaction.response.send_message(render({}, 'help'), ephemeral=True)

    @client.tree.command(name='관찰', description='전체 현황을 15초마다 최대 10분간 갱신합니다', guild=scope)
    async def watch(interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True, thinking=True)
        async with client.watch_lock:
            await client.stop_watch(interaction.user.id)
            await interaction.edit_original_response(content=await client.get_text() +
                '\n15초 간격 관찰 중 · 최대 10분 · /중지로 종료', allowed_mentions=discord.AllowedMentions.none())
            client.watchers[interaction.user.id] = asyncio.create_task(client.observe(interaction))

    @client.tree.command(name='중지', description='내 실시간 관찰을 중지합니다', guild=scope)
    async def stop(interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True, thinking=True)
        async with client.watch_lock:
            stopped = await client.stop_watch(interaction.user.id)
        await interaction.edit_original_response(content='관찰을 중지했습니다.' if stopped else '진행 중인 관찰이 없습니다.')

    return client


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ledger', type=Path, default=Path(__file__).resolve().parents[1] / '.orchestration' / 'orchestration.sqlite3')
    parser.add_argument('--work-items', type=Path)
    parser.add_argument('--view', choices=['status', 'blog', 'approvals', 'health'], default='status')
    parser.add_argument('--connect', action='store_true', help='Explicitly connect and respond in Discord')
    parser.add_argument('--register', action='store_true', help='Upsert the eight commands in the configured guild')
    args = parser.parse_args()
    if not args.connect:
        if args.register:
            parser.error('--register requires --connect')
        print(render(snapshot(args.ledger, args.work_items), args.view))
        return
    try:
        access = access_from_env(os.environ)
        token = os.environ.get('ALEFRONTIER_DISCORD_BOT_TOKEN', '').strip()
        if not token or any(c.isspace() for c in token):
            raise ValueError('Set the bot token locally; never paste it into chat.')
        client = create_client(access, args.ledger, args.work_items, args.register)
        client.run(token, log_handler=None)
    except (ValueError, ImportError):
        print('설정 또는 discord.py 설치를 확인하세요. docs/discord-status-bot.md 참고.', file=sys.stderr)
        raise SystemExit(2) from None
    except Exception:
        print('Discord 연결 실패. 토큰·설치·네트워크를 로컬에서 확인하세요.', file=sys.stderr)
        raise SystemExit(1) from None


if __name__ == '__main__':
    main()
