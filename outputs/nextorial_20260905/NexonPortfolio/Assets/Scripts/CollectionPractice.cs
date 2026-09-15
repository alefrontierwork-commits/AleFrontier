using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class CollectionPractice : MonoBehaviour
{
    // Start is called before the first frame update
    private const string ItemToAdd = "Coin";
    private void Start()
    {
        List<string> itemNames = new List<string>
        {
            "Potion", "Sword", "Shield"
        };


        Debug.Log("추가 후 개수: " + itemNames.Count);
        Debug.Log("Sword 포함 여부: " + itemNames.Contains("Sword"));

        itemNames.Remove("Shield");

        Debug.Log("삭제 후 개수: " + itemNames.Count);

        foreach (string itemName in itemNames)
        {
            Debug.Log(itemName);
        }

        Dictionary<string, int> itemCounts = new Dictionary<string, int>
        {
            { "Potion", 1 }, {"Sword", 1}, {"Shield", 1 }
        };

        if (itemCounts.ContainsKey(ItemToAdd))
        {
            itemCounts[ItemToAdd]++;
        }
        else
        {
            itemCounts[ItemToAdd] = 1;
        }

        foreach (KeyValuePair<string, int> item in itemCounts)
        {
            Debug.Log($"{item.Key}: {item.Value}");
        }

        GameSettings.PrintMaxInventorySlots();
    }
}

    // Update is called once per frame



