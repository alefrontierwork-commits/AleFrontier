import os
import traceback

import unreal


PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPORT_PATH = os.path.join(PROJECT_DIR, "Saved", "BuildReports", "enemy_clearance_report.txt")
MAP_PATH = "/Game/Outant/Maps/L_Outant_Blockout"

ACTORS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
LEVELS = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)

BLOCKER_WORDS = (
    "Wall",
    "Rail",
    "Cover",
    "Machine",
    "Cliff",
    "Crate",
    "ControlDesk",
    "Blocker",
    "Gate",
)


def write(lines):
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as report:
        report.write("\n".join(lines) + "\n")


def intersects(enemy, blocker, clearance=25.0):
    enemy_origin, enemy_extent = enemy.get_actor_bounds(False)
    block_origin, block_extent = blocker.get_actor_bounds(False)
    return (
        abs(enemy_origin.x - block_origin.x) < enemy_extent.x + block_extent.x + clearance
        and abs(enemy_origin.y - block_origin.y) < enemy_extent.y + block_extent.y + clearance
        and abs(enemy_origin.z - block_origin.z) < enemy_extent.z + block_extent.z
    )


def validate():
    if not LEVELS.load_level(MAP_PATH):
        raise RuntimeError(f"Could not load map: {MAP_PATH}")

    actors = ACTORS.get_all_level_actors()
    enemies = sorted(
        [actor for actor in actors if actor.get_actor_label().startswith("ENEMY_")],
        key=lambda actor: actor.get_actor_label(),
    )
    blockers = [
        actor
        for actor in actors
        if any(word in actor.get_actor_label() for word in BLOCKER_WORDS)
    ]

    lines = [f"ENEMY_CLEARANCE_AUDIT enemies={len(enemies)} blockers={len(blockers)}"]
    failures = []
    for enemy in enemies:
        overlaps = [
            blocker.get_actor_label()
            for blocker in blockers
            if blocker != enemy and intersects(enemy, blocker)
        ]
        location = enemy.get_actor_location()
        if overlaps:
            failures.append((enemy.get_actor_label(), overlaps))
            lines.append(
                f"FAIL {enemy.get_actor_label()} at=({location.x:.0f},{location.y:.0f},{location.z:.0f}) "
                f"overlaps={','.join(overlaps)}"
            )
        else:
            lines.append(
                f"PASS {enemy.get_actor_label()} at=({location.x:.0f},{location.y:.0f},{location.z:.0f})"
            )

    sequence_actors = [
        actor for actor in actors if isinstance(actor, unreal.LevelSequenceActor)
    ]
    autoplay = []
    for actor in sequence_actors:
        settings = actor.get_editor_property("playback_settings")
        if settings.get_editor_property("auto_play"):
            autoplay.append(actor.get_actor_label())
    if autoplay:
        failures.append(("AUTOPLAY", autoplay))
        lines.append("FAIL autoplay_sequence=" + ",".join(autoplay))
    else:
        lines.append("PASS autoplay_sequence=none")

    if len(enemies) != 12:
        failures.append(("ENEMY_COUNT", [str(len(enemies))]))
        lines.append(f"FAIL expected_enemy_count=12 actual={len(enemies)}")

    if failures:
        lines.append(f"AUDIT_FAILED count={len(failures)}")
        write(lines)
        raise RuntimeError(f"Enemy clearance audit failed: {failures}")

    lines.append("AUDIT_COMPLETE all_enemy_placements_clear")
    write(lines)
    unreal.log("[EnemyClearance] AUDIT_COMPLETE all_enemy_placements_clear")


try:
    validate()
except Exception as exc:
    if not os.path.exists(REPORT_PATH):
        write(["AUDIT_CRASH", repr(exc), traceback.format_exc()])
    raise
