using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace AleFrontier.InputLab.Editor
{
    /// <summary>
    /// 블로그 실습용 InputLab 장면을 만든다.
    /// 에디터: 상단 메뉴 [Tools] → [InputLab] → [Build InputLab Scene]
    /// 배치 모드: -executeMethod AleFrontier.InputLab.Editor.InputLabSceneBuilder.BuildFromCommandLine
    /// </summary>
    public static class InputLabSceneBuilder
    {
        public const string ScenePath = "Assets/Scenes/InputLab.unity";
        private const string FloorMaterialPath = "Assets/Materials/M_Floor.mat";
        private const string PlayerMaterialPath = "Assets/Materials/M_Item.mat";

        [MenuItem("Tools/InputLab/Build InputLab Scene")]
        public static void BuildFromMenu()
        {
            if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
            {
                return;
            }
            Build();
        }

        public static void BuildFromCommandLine()
        {
            Build();
            EditorApplication.Exit(0);
        }

        private static void Build()
        {
            Scene scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);

            GameObject cameraObject = new GameObject("Main Camera");
            cameraObject.tag = "MainCamera";
            cameraObject.AddComponent<Camera>();
            cameraObject.AddComponent<AudioListener>();
            cameraObject.transform.position = new Vector3(0f, 8f, -8f);
            cameraObject.transform.rotation = Quaternion.Euler(45f, 0f, 0f);

            GameObject lightObject = new GameObject("Directional Light");
            Light light = lightObject.AddComponent<Light>();
            light.type = LightType.Directional;
            light.intensity = 1f;
            lightObject.transform.rotation = Quaternion.Euler(50f, -30f, 0f);

            GameObject floor = GameObject.CreatePrimitive(PrimitiveType.Plane);
            floor.name = "Floor";
            floor.transform.localScale = new Vector3(2f, 1f, 2f);
            ApplyMaterial(floor, FloorMaterialPath);

            GameObject player = GameObject.CreatePrimitive(PrimitiveType.Cube);
            player.name = "Player";
            player.transform.position = new Vector3(0f, 0.5f, 0f);
            ApplyMaterial(player, PlayerMaterialPath);

            player.AddComponent<InputModeReporter>();
            // 실습 시작 상태: 기존 방식만 켜 두고 오류를 재현한다.
            player.AddComponent<OldInputMover>().enabled = true;
            player.AddComponent<NewInputMover>().enabled = false;
            player.AddComponent<ActionInputMover>().enabled = false;

            EditorSceneManager.SaveScene(scene, ScenePath);
            AssetDatabase.SaveAssets();
            Debug.Log($"[InputLab] Scene saved: {ScenePath}");
        }

        private static void ApplyMaterial(GameObject target, string materialPath)
        {
            Material material = AssetDatabase.LoadAssetAtPath<Material>(materialPath);
            if (material != null)
            {
                target.GetComponent<MeshRenderer>().sharedMaterial = material;
            }
        }
    }
}
