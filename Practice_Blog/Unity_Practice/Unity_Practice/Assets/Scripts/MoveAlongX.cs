using UnityEngine;

public class MoveAlongX : MonoBehaviour
{
    [SerializeField] private float unitsPerSecond = 1f;

    private void Update()
    {
        transform.position +=
            Vector3.right * unitsPerSecond * Time.deltaTime;
    }
}