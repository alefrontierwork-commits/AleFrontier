using System.Collections;
using System.Collections.Generic;
using System.Text;
using TMPro;
using UnityEngine;

public class InventoryUI : MonoBehaviour
{
    // Start is called before the first frame update
    public TMP_Text inventoryText;
    private void Update()
    {
        if(inventoryText == null)
        {
            Debug.LogWarning("Inventory Text가 Inspector에 연결되지 않았습니다.");
            enabled = false;
            return;
        }

        if (Inventory.items.Count == 0)
        {
            inventoryText.text = "";
            return;
        }

        StringBuilder result = new StringBuilder();

        foreach (var item in Inventory.items)
        {
            result.AppendLine($"{item.Key} {item.Value}");
        }


        inventoryText.text = result.ToString();
        // Update is called once per frame


    }
}
