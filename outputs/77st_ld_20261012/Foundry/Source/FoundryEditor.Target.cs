using UnrealBuildTool;

public class FoundryEditorTarget : TargetRules
{
    public FoundryEditorTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Editor;
        DefaultBuildSettings = BuildSettingsVersion.V6;
        ExtraModuleNames.Add("Foundry");
    }
}
