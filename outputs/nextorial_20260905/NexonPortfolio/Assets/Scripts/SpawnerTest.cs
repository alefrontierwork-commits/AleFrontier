using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class SpawnerTest : MonoBehaviour
{
    // Start is called before the first frame update
    [SerializeField] private GameObject monsterPrefab;

    // Update is called once per frame
    void Update()
    {
        if (!Input.GetKeyDown(KeyCode.Space))
        {
            return;
        }

        if (monsterPrefab == null)
        {
            Debug.LogWarning("Monster Prefab이 Inspector에 연결되지 않았습니다.");
            return;
        }

        Instantiate(monsterPrefab, Vector3.zero, Quaternion.identity);
    }
}
