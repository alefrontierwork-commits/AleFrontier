using System;
using System.IO;
using UnityEngine;

[Serializable]
public sealed class SaveData
{
    public int level = 1;
    public int coins;
}

public static class LocalSave
{
    public static void Write(string path, SaveData data)
    {
        if (data == null) throw new ArgumentNullException(nameof(data));
        var directory = Path.GetDirectoryName(path);
        if (!string.IsNullOrEmpty(directory)) Directory.CreateDirectory(directory);
        var temporary = path + ".tmp";
        File.WriteAllText(temporary, JsonUtility.ToJson(data));
        if (File.Exists(path)) File.Replace(temporary, path, null);
        else File.Move(temporary, path);
    }

    public static bool TryRead(string path, out SaveData data)
    {
        data = null;
        if (!File.Exists(path)) return false;
        try
        {
            data = JsonUtility.FromJson<SaveData>(File.ReadAllText(path));
            return data != null && data.level >= 1 && data.coins >= 0;
        }
        catch (Exception error) when (error is IOException || error is ArgumentException)
        {
            return false;
        }
    }
}
