using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class GameSettings
{
    public const int MaxInventorySlots = 20;

    public static void PrintMaxInventorySlots()
    {
        Debug.Log("최대 인벤토리 칸:" + MaxInventorySlots);
    }
}
