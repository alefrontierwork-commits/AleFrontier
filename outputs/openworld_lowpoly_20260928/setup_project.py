import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT / 'AshCity'
UE = Path('C:/Program Files/Epic Games/UE_5.7')

def log(paths, summary):
    subprocess.run(['powershell', '-ExecutionPolicy', 'Bypass', '-File',
        'C:/AleFrontier/scripts/log_obsidian_event.ps1', '-Event', 'MODIFIED',
        '-Task', 'Seamless lowpoly world', '-Summary', summary,
        '-Artifact', '; '.join(str(p) for p in paths)], check=True)

def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise RuntimeError(f'Preserving existing file: {path}')
    path.write_text(content, encoding='utf-8')
    log([path], 'Created project configuration')

if __name__ == '__main__':
    ROOT.joinpath('evidence').mkdir(exist_ok=True)
    ROOT.joinpath('Previews').mkdir(exist_ok=True)
    write(PROJECT / 'AshCity.uproject', json.dumps({
        'FileVersion': 3, 'EngineAssociation': '5.7', 'Category': 'Portfolio',
        'Description': 'Original seamless low-poly city blockout. Six districts and ruined affluent core.',
        'Plugins': [{'Name': n, 'Enabled': True} for n in
            ('PythonScriptPlugin', 'EditorScriptingUtilities', 'EnhancedInput', 'ControlRig', 'FullBodyIK')]}, indent=2))
    write(PROJECT / 'Config/DefaultEngine.ini', '''[URL]
GameName=AshCity
[/Script/EngineSettings.GameMapsSettings]
EditorStartupMap=/Game/AshCity/Maps/L_AshCity
GameDefaultMap=/Game/AshCity/Maps/L_AshCity
GlobalDefaultGameMode=/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.BP_ThirdPersonGameMode_C
[/Script/Engine.RendererSettings]
r.AllowStaticLighting=False
r.DynamicGlobalIlluminationMethod=0
r.ReflectionMethod=0
r.Shadow.Virtual.Enable=0
r.DefaultFeature.AutoExposure=False
r.DefaultFeature.MotionBlur=False
[/Script/WindowsTargetPlatform.WindowsTargetSettings]
DefaultGraphicsRHI=DefaultGraphicsRHI_DX11
[/Script/Engine.Engine]
NearClipPlane=10.0
[/Script/PythonScriptPlugin.PythonScriptPluginSettings]
bRemoteExecution=False
''')
    source = UE / 'Templates/TP_ThirdPersonBP/Config/DefaultInput.ini'
    write(PROJECT / 'Config/DefaultInput.ini', source.read_text())
    write(PROJECT / 'Config/DefaultGame.ini', '''[/Script/EngineSettings.GeneralProjectSettings]
ProjectName=Ash City Blockout
Description=Original low-poly seamless traversal prototype
''')
    sources = [
        (UE/'Templates/TP_ThirdPersonBP/Content/ThirdPerson/Blueprints', PROJECT/'Content/ThirdPerson/Blueprints'),
        (UE/'Templates/TemplateResources/High/Characters/Content', PROJECT/'Content/Characters'),
        (UE/'Templates/TemplateResources/High/Input/Content', PROJECT/'Content/Input')]
    for source, destination in sources:
        shutil.copytree(source, destination)
        log([destination], 'Copied installed Epic third-person template assets for local Unreal use')
