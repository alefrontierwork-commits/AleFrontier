using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class DeltaTimeComparison : MonoBehaviour
{
    // Start is called before the first frame update
    [SerializeField] private float moveSpeed = 3f;
    [SerializeField] private bool useDeltaTime = true;


    private void Update()
    {
        float timeMultiplier = useDeltaTime ? Time.deltaTime : 1f;

        transform.Translate(Vector3.right * moveSpeed *  timeMultiplier);
        
    }

    // Update is called once per frame
}
