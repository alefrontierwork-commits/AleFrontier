using UnityEngine;

public sealed class TopDownMover : MonoBehaviour
{
    [SerializeField] private float speed = 4f;
    private Rigidbody2D body;
    private Vector2 direction;

    private void Awake() => body = GetComponent<Rigidbody2D>();

    private void Update()
    {
        direction = new Vector2(Input.GetAxisRaw("Horizontal"), Input.GetAxisRaw("Vertical"));
        direction = Vector2.ClampMagnitude(direction, 1f);
    }

    private void FixedUpdate()
    {
        if (body != null)
            body.MovePosition(body.position + direction * speed * Time.fixedDeltaTime);
    }
}
