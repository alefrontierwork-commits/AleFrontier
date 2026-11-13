using UnityEngine;
using UnityEngine.InputSystem;

namespace AleFrontier.InputLab
{
    /// <summary>
    /// [해결 B-1] 새 Input System으로 키보드를 직접 읽어 WASD·방향키 이동.
    /// Input Action 없이 가장 빠르게 옮길 수 있는 방법이다.
    /// </summary>
    public class NewInputMover : MonoBehaviour
    {
        [SerializeField] private float speed = 3f;

        private bool loggedFirstInput;

        private void Update()
        {
            Keyboard keyboard = Keyboard.current;
            if (keyboard == null)
            {
                return; // 키보드가 연결되지 않은 환경(모바일 등)
            }

            float x = 0f;
            float z = 0f;
            if (keyboard.aKey.isPressed || keyboard.leftArrowKey.isPressed) x -= 1f;
            if (keyboard.dKey.isPressed || keyboard.rightArrowKey.isPressed) x += 1f;
            if (keyboard.sKey.isPressed || keyboard.downArrowKey.isPressed) z -= 1f;
            if (keyboard.wKey.isPressed || keyboard.upArrowKey.isPressed) z += 1f;

            Vector3 direction = new Vector3(x, 0f, z);
            if (direction.sqrMagnitude > 0f && !loggedFirstInput)
            {
                Debug.Log($"[InputLab] NewInputMover 입력 수신 ({x}, {z})");
                loggedFirstInput = true;
            }

            transform.Translate(direction.normalized * speed * Time.deltaTime, Space.World);
        }
    }
}
