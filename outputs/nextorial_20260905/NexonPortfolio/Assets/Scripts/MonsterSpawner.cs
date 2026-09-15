using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class MonsterSpawner : MonoBehaviour
{
    // Start is called before the first frame update

    public GameObject MonsterPrefab;
    public float spawnInterval = 3f;
    public float spawnRangeX = 6f;
    public float spawnRangeY = 3f;

    void Start()
    {
        if(MonsterPrefab == null)
        {
            Debug.LogWarning("Monster Prefab이 Inspector에 연결되지 않았습니다.");
            enabled = false;
            return;
        }

        StartCoroutine(SpawnLoop());    
    }

    private IEnumerator SpawnLoop()
    {
        while(true)
        {
            yield return new WaitForSeconds(spawnInterval);

            Vector3 spawnPosition = new Vector3
            (
                Random.Range(-spawnRangeX, spawnRangeX),
                Random.Range(-spawnRangeY, spawnRangeY),
                0f
            );

            Instantiate(MonsterPrefab, spawnPosition, Quaternion.identity );
            }
        }
    }