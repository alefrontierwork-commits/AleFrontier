using System;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

public static class RobotProjectChecks
{
    public static void Run()
    {
        var position = Vector2.zero;
        var heading = 0f;
        RoverMath.Step(ref position, ref heading, 0.5f, 0.5f, 0.4f, 2f);
        if (Mathf.Abs(position.x - 1f) > 0.0001f || Mathf.Abs(position.y) > 0.0001f)
            throw new Exception("straight motion failed");
        var safety = new RoverSafety();
        if (safety.Apply(0.5f, 0.5f, 0.6f, 2f, false) != Vector2.zero)
            throw new Exception("stale command failed");
        safety.Apply(0.5f, 0.5f, 0f, 2f, true);
        if (safety.Apply(0.5f, 0.5f, 0f, 2f, false) != Vector2.zero)
            throw new Exception("emergency stop latch failed");
        if (!safety.Reset(2f, 0f, 0f)) throw new Exception("reset failed");
        Debug.Log("ROBOT_UNITY_CHECKS_PASSED");
    }

    public static void CreateScene()
    {
        if (!AssetDatabase.IsValidFolder("Assets/Scenes")) AssetDatabase.CreateFolder("Assets", "Scenes");
        var scene = EditorSceneManager.NewScene(NewSceneSetup.DefaultGameObjects, NewSceneMode.Single);
        var rover = GameObject.CreatePrimitive(PrimitiveType.Cube);
        rover.name = "TwoWheelRover";
        rover.transform.localScale = new Vector3(0.5f, 0.3f, 0.1f);
        UnityEngine.Object.DestroyImmediate(rover.GetComponent<BoxCollider>());
        rover.AddComponent<BoxCollider2D>();
        rover.AddComponent<RoverDemo>();
        var wall = GameObject.CreatePrimitive(PrimitiveType.Cube);
        wall.name = "Obstacle";
        wall.transform.position = new Vector3(3f, 0f, 0f);
        wall.transform.localScale = new Vector3(0.3f, 2f, 0.1f);
        UnityEngine.Object.DestroyImmediate(wall.GetComponent<BoxCollider>());
        wall.AddComponent<BoxCollider2D>();
        EditorSceneManager.SaveScene(scene, "Assets/Scenes/RobotDemo.unity");
        Debug.Log("ROBOT_UNITY_SCENE_CREATED");
    }
}
