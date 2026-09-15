using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public static class Inventory
{
    public static Dictionary<string, int> items = new Dictionary<string, int>();

    public static void AddItem(string name)
    {
        if(string.IsNullOrWhiteSpace(name))
        {
            return;
        }

        if(items.ContainsKey(name))
        {
            items[name]++;
        }
        else
        {
            items[name] = 1;
        }
    }
}
