using UnityEngine;
using UnityEngine.InputSystem;

namespace AleFrontier.InputLab
{
    /// <summary>
    /// [해결 B-2] Input Action으로 WASD·방향키 이동.
    /// Enable Action On Start를 끄면 Action이 비활성 상태로 남아
    /// "오류는 없는데 키가 반응하지 않는" 상황을 재현할 수 있다.
    /// </summary>
    public class ActionInputMover : MonoBehaviour
    {
        [SerializeField] private float speed = 3f;
        [SerializeField] private bool enableActionOnStart = true;

        private InputAction moveAction;
        private bool loggedFirstInput;

        public bool EnableActionOnStart
        {
            get => enableActionOnStart;
            set => enableActionOnStart = value;
        }

        public bool IsActionEnabled => moveAction != null && moveAction.enabled;

        private void Awake()
        {
            moveAction = new InputAction("Move", InputActionType.Value, expectedControlType: "Vector2");
            moveAction.AddCompositeBinding("2DVector")
                .With("Up", "<Keyboard>/w")
                .With("Down", "<Keyboard>/s")
                .With("Left", "<Keyboard>/a")
                .With("Right", "<Keyboard>/d");
            moveAction.AddCompositeBinding("2DVector")
                .With("Up", "<Keyboard>/upArrow")
                .With("Down", "<Keyboard>/downArrow")
                .With("Left", "<Keyboard>/leftArrow")
                .With("Right", "<Keyboard>/rightArrow");
        }

        private void OnEnable()
        {
            if (enableActionOnStart)
            {
                moveAction.Enable();
            }
            Debug.Log($"[InputLab] Move Action enabled = {moveAction.enabled}");
        }

        private void OnDisable()
        {
            moveAction.Disable();
        }

        private void OnDestroy()
        {
            moveAction.Dispose();
        }

        private void Update()
        {
            Vector2 input = moveAction.ReadValue<Vector2>();
            Vector3 direction = new Vector3(input.x, 0f, input.y);
            if (direction.sqrMagnitude > 0f && !loggedFirstInput)
            {
                Debug.Log($"[InputLab] ActionInputMover 입력 수신 ({input.x}, {input.y})");
                loggedFirstInput = true;
            }

            transform.Translate(direction.normalized * speed * Time.deltaTime, Space.World);
        }
    }
}
