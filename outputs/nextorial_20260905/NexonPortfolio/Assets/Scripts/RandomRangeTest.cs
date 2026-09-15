using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class RandomRangeTest : MonoBehaviour
{
    // Start is called before the first frame update

    private const int ItemTypeCount = 3;
    private const float SpawnRangeX = 6f;
    private const float SpawnRangeY = 3f;

    private void Start()
    {
        int randomIndex = Random.Range(0, ItemTypeCount);

        Vector3 randomPosition = new Vector3(Random.Range(-SpawnRangeX, SpawnRangeY), Random.Range(-SpawnRangeY, SpawnRangeY), 0f);

        Debug.Log($"·£´ý ÀÎµ¦½º: {randomIndex}");
        Debug.Log($"·£´ý À§Ä¡: {randomPosition}");
    }

    // Update is called once per frame
}
