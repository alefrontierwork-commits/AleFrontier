using UnrealBuildTool;

public class FoundryTarget : TargetRules
{
    public FoundryTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Game;
        DefaultBuildSettings = BuildSettingsVersion.V6;
        ExtraModuleNames.Add("Foundry");
    }
}
