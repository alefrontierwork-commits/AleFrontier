using UnityEngine;

public class RotateObject : MonoBehaviour
{
    [SerializeField] private float degreesPerSecond = 45f;

    private void Update()
    {
        transform.Rotate(
            0f,
            degreesPerSecond * Time.deltaTime,
            0f,
            Space.Self
        );
    }
}