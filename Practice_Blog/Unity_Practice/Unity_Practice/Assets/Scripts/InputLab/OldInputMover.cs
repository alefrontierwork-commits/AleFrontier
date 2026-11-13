using UnityEngine;

namespace AleFrontier.InputLab
{
    /// <summary>
    /// [오류 재현용] 기존 Input Manager 방식(UnityEngine.Input)으로 WASD·방향키 이동.
    /// Active Input Handling이 "Input System Package (New)"이면 매 프레임 InvalidOperationException이 발생한다.
    /// </summary>
    public class OldInputMover : MonoBehaviour
    {
        [SerializeField] private float speed = 3f;

        private bool loggedFirstInput;

        private void Update()
        {
            // Edit > Project Settings > Input Manager에 정의된 기본 축 이름
            float x = Input.GetAxisRaw("Horizontal");
            float z = Input.GetAxisRaw("Vertical");

            Vector3 direction = new Vector3(x, 0f, z);
            if (direction.sqrMagnitude > 0f && !loggedFirstInput)
            {
                Debug.Log($"[InputLab] OldInputMover 입력 수신 ({x}, {z})");
                loggedFirstInput = true;
            }

            transform.Translate(direction.normalized * speed * Time.deltaTime, Space.World);
        }
    }
}
