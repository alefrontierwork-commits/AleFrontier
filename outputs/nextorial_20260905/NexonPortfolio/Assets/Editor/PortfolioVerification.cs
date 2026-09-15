using System;
using System.Collections;
using System.IO;
using System.Reflection;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

[InitializeOnLoad]
public static class PortfolioVerification
{
    static PortfolioVerification()
    {
        EditorApplication.playModeStateChanged += state =>
        {
            if (state == PlayModeStateChange.EnteredPlayMode && SessionState.GetBool("PortfolioVerify", false))
                new GameObject("VerificationRunner").AddComponent<PortfolioVerificationRunner>();
        };
    }

    public static void Run()
    {
        Directory.CreateDirectory("Verification");
        File.WriteAllText("Verification/results.txt", "Unity Play Mode verification\n");
        EditorSceneManager.OpenScene("Assets/Scenes/Main.unity");
        SessionState.SetBool("PortfolioVerify", true);
        EditorApplication.EnterPlaymode();
    }
}

public class PortfolioVerificationRunner : MonoBehaviour
{
    private bool failed;
    private void Check(bool condition, string name)
    {
        File.AppendAllText("Verification/results.txt", (condition ? "PASS " : "FAIL ") + name + "\n");
        if (!condition) failed = true;
    }

    private IEnumerator Start()
    {
        yield return null;
        var player = FindObjectOfType<Player>();
        var controller = FindObjectOfType<PlayerController>();
        var spawner = FindObjectOfType<MonsterSpawner>();
        var item = FindObjectOfType<Item>();
        var ui = FindObjectOfType<InventoryUI>();
        Check(player && controller && spawner && item && ui, "Main scene required components");
        if (!player || !controller || !spawner || !item || !ui) { Finish(); yield break; }
        Check(spawner.enabled && spawner.MonsterPrefab, "Configured spawner remains enabled");

        player.transform.position = new Vector3(50, -50, 0);
        yield return null;
        yield return null;
        Check(Mathf.Abs(player.transform.position.x - 8) < .01f && Mathf.Abs(player.transform.position.y + 4.5f) < .01f, "Movement boundary clamps position");

        Inventory.items.Clear();
        player.transform.position = item.transform.position;
        Physics2D.SyncTransforms();
        yield return new WaitForSeconds(.3f);
        Check(item == null && Inventory.items.Count > 0, "Physics trigger collects and removes item");
        Check(ui.inventoryText && !string.IsNullOrEmpty(ui.inventoryText.text), "Collected item appears in TMP UI");

        int beforeSpawn = FindObjectsOfType<Monster>().Length;
        yield return new WaitForSeconds(spawner.spawnInterval + .2f);
        var monsters = FindObjectsOfType<Monster>();
        Check(monsters.Length > beforeSpawn, "Coroutine increases monster count in Play Mode");
        if (monsters.Length > 0)
        {
            var target = monsters[0];
            Check(Mathf.Abs(target.transform.position.x) <= spawner.spawnRangeX && Mathf.Abs(target.transform.position.y) <= spawner.spawnRangeY, "Spawn position within configured range");
            player.transform.position = target.transform.position;
            Physics2D.SyncTransforms();
            int hp = player.hp;
            yield return new WaitForSeconds(.3f);
            Check(player.hp == hp - target.ContactDamage, "Monster contact reduces player HP once on entry");
            int targetHp = target.hp;
            typeof(Player).GetMethod("Attack", BindingFlags.Instance | BindingFlags.NonPublic).Invoke(player, null);
            Check(target.hp == Mathf.Max(0, targetHp - player.attackDamage), "Attack method finds nearby monster and reduces HP");
            typeof(Player).GetMethod("Attack", BindingFlags.Instance | BindingFlags.NonPublic).Invoke(player, null);
            yield return null;
            Check(target == null, "Second attack destroys 30 HP monster");
        }
        Inventory.items.Clear();
        Inventory.AddItem("Potion");
        Inventory.AddItem("Potion");
        Inventory.AddItem(" ");
        Check(Inventory.items.Count == 1 && Inventory.items["Potion"] == 2, "Inventory stacks duplicates and rejects blank names");
        Finish();
    }

    private void Finish()
    {
        File.AppendAllText("Verification/results.txt", "LIMIT: keyboard input and visual playback require manual verification.\n");
        SessionState.SetBool("PortfolioVerify", false);
        EditorApplication.Exit(failed ? 1 : 0);
    }
}
