using UnityEngine;

public sealed class RoverDemo : MonoBehaviour
{
    [SerializeField] private float wheelBaseMeters = 0.4f;
    [SerializeField] private float forwardMetersPerSecond = 0.5f;
    [SerializeField] private float turnRadiansPerSecond = 1f;
    private readonly RoverSafety safety = new RoverSafety();
    private float headingRadians;

    private void Update()
    {
        var forward = Input.GetAxisRaw("Vertical") * forwardMetersPerSecond;
        var turn = Input.GetAxisRaw("Horizontal") * turnRadiansPerSecond;
        var left = forward - turn * wheelBaseMeters / 2f;
        var right = forward + turn * wheelBaseMeters / 2f;
        var origin = transform.position + transform.right * 0.35f;
        var obstacle = Physics2D.Raycast(origin, transform.right, 10f);
        var distance = obstacle.collider ? obstacle.distance : 10f;
        if (Input.GetKeyDown(KeyCode.R)) safety.Reset(distance, left, right);
        var command = safety.Apply(left, right, 0, distance, Input.GetKeyDown(KeyCode.Space));
        var position = (Vector2)transform.position;
        RoverMath.Step(ref position, ref headingRadians, command.x, command.y, wheelBaseMeters, Time.deltaTime);
        transform.SetPositionAndRotation(position, Quaternion.Euler(0, 0, headingRadians * Mathf.Rad2Deg));
    }
}
