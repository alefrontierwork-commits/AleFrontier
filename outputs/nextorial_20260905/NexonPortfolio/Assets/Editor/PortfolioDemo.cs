using System.Collections;
using System.IO;
using System.Reflection;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

[InitializeOnLoad]
public static class PortfolioDemo
{
    static PortfolioDemo()
    {
        EditorApplication.playModeStateChanged += state =>
        {
            if (state == PlayModeStateChange.EnteredPlayMode && SessionState.GetBool("PortfolioDemo", false))
                new GameObject("AutomatedDemo").AddComponent<PortfolioDemoRunner>();
        };
    }
    public static void Run()
    {
        Directory.CreateDirectory("Media/frames");
        EditorSceneManager.OpenScene("Assets/Scenes/Main.unity");
        SessionState.SetBool("PortfolioDemo", true);
        EditorApplication.EnterPlaymode();
    }
}

public class PortfolioDemoRunner : MonoBehaviour
{
    private IEnumerator Start()
    {
        yield return null;
        var player = FindObjectOfType<Player>();
        var item = FindObjectOfType<Item>();
        var camera = Camera.main;
        if (!player || !item || !camera) { EditorApplication.Exit(1); yield break; }
        var target = FindObjectOfType<Monster>();
        var canvas = FindObjectOfType<Canvas>();
        var rt = new RenderTexture(720, 405, 24);
        var texture = new Texture2D(720, 405, TextureFormat.RGB24, false);
        camera.targetTexture = rt;
        if (canvas)
        {
            canvas.renderMode = RenderMode.ScreenSpaceCamera;
            canvas.worldCamera = camera;
            canvas.planeDistance = 1;
        }
        Inventory.items.Clear();
        Vector3 pickup = item.transform.position;
        var attack = typeof(Player).GetMethod("Attack", BindingFlags.Instance | BindingFlags.NonPublic);
        File.WriteAllText("Media/capture.txt", "Automated Unity Play Mode camera capture. 120 frames, 720x405, nominal 10 fps. Movement is scripted and Attack is called through reflection; this is not keyboard-input verification.\n");
        for (int frame = 0; frame < 120; frame++)
        {
            if (frame > 9 && frame < 40)
                player.transform.position = Vector3.MoveTowards(player.transform.position, pickup, .15f);
            if (frame > 49 && frame < 85 && target)
                player.transform.position = Vector3.MoveTowards(player.transform.position, target.transform.position, .15f);
            if ((frame == 85 || frame == 95) && target) attack.Invoke(player, null);
            Physics2D.SyncTransforms();
            yield return new WaitForSeconds(.1f);
            Canvas.ForceUpdateCanvases();
            camera.Render();
            RenderTexture.active = rt;
            texture.ReadPixels(new Rect(0, 0, 720, 405), 0, 0);
            texture.Apply();
            File.WriteAllBytes("Media/frames/" + frame.ToString("D4") + ".png", texture.EncodeToPNG());
            RenderTexture.active = null;
        }
        File.AppendAllText("Media/capture.txt", "Captured all 120 frames.\n");
        SessionState.SetBool("PortfolioDemo", false);
        EditorApplication.Exit(0);
    }
}
