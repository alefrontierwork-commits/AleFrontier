using System;
using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

public static class BlogProjectChecks
{
    public static void CreateMovementScene()
    {
        if (!AssetDatabase.IsValidFolder("Assets/Scenes")) AssetDatabase.CreateFolder("Assets", "Scenes");
        var scene = EditorSceneManager.NewScene(NewSceneSetup.DefaultGameObjects, NewSceneMode.Single);
        var player = GameObject.CreatePrimitive(PrimitiveType.Cube);
        player.name = "Player";
        UnityEngine.Object.DestroyImmediate(player.GetComponent<BoxCollider>());
        player.AddComponent<BoxCollider2D>();
        var body = player.AddComponent<Rigidbody2D>();
        body.gravityScale = 0;
        body.freezeRotation = true;
        player.AddComponent<TopDownMover>();
        EditorSceneManager.SaveScene(scene, "Assets/Scenes/MovementDemo.unity");
        Debug.Log("BLOG_MOVEMENT_SCENE_CREATED");
    }

    public static void Run()
    {
        var path = Path.Combine(Path.GetTempPath(), "alefrontier-blog-save-" + Guid.NewGuid() + ".json");
        try
        {
            if (LocalSave.TryRead(path, out _)) throw new Exception("missing file accepted");
            LocalSave.Write(path, new SaveData { level = 3, coins = 7 });
            if (!LocalSave.TryRead(path, out var loaded) || loaded.level != 3 || loaded.coins != 7)
                throw new Exception("round trip failed");
            File.WriteAllText(path, "broken json");
            if (LocalSave.TryRead(path, out _)) throw new Exception("corrupt file accepted");
            Debug.Log("BLOG_PROJECT_CHECKS_PASSED");
        }
        finally
        {
            if (File.Exists(path)) File.Delete(path);
            if (File.Exists(path + ".tmp")) File.Delete(path + ".tmp");
        }
    }
}
