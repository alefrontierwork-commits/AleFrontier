using System.Collections;
using System.Collections.Generic;
using Unity.VisualScripting;
using UnityEngine;

public class Lifecycle : MonoBehaviour
{
    // Start is called before the first frame update
    [SerializeField] private float moveSpeed = 3f;
    [SerializeField] private bool useDeltaTime = true;

    private bool hasLoggedFixedUpdate;

    private void Awake()
    {
        Debug.Log("Awake: 오브젝트 초기화");
    }
    
    private void Start()
    {
        Debug.Log("Start: 첫 프레임 전에 한 번 실행");
    }

    private void Update()
    {
        float timeMultiplier = useDeltaTime ? Time.deltaTime : 1f;
        transform.Translate(Vector3.right * moveSpeed * timeMultiplier);
    }

    // Update is called once per frame
    private void FixedUpdate()
    {
        if (hasLoggedFixedUpdate)
        {
            return;
        }

        Debug.Log("FixedUpdate: 일정한 물리 시간 간격으로 실행");
        hasLoggedFixedUpdate = true;
    }
}
