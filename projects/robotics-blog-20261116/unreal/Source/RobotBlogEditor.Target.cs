using UnrealBuildTool;

public class RobotBlogEditorTarget : TargetRules
{
    public RobotBlogEditorTarget(TargetInfo Target) : base(Target)
    {
        Type = TargetType.Editor;
        DefaultBuildSettings = BuildSettingsVersion.V7;
        IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_8;
        ExtraModuleNames.Add("RobotBlog");
    }
}
