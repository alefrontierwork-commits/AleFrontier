using UnityEngine;

namespace AleFrontier.InputLab
{
    /// <summary>
    /// Play Mode 시작 시 현재 프로젝트의 Active Input Handling 값을 Console에 출력한다.
    /// 스크립팅 심볼 ENABLE_INPUT_SYSTEM / ENABLE_LEGACY_INPUT_MANAGER는
    /// Player 설정의 Active Input Handling 값에 따라 Unity가 자동으로 정의한다.
    /// </summary>
    public class InputModeReporter : MonoBehaviour
    {
        public static string CurrentMode
        {
            get
            {
#if ENABLE_INPUT_SYSTEM && ENABLE_LEGACY_INPUT_MANAGER
                return "Both";
#elif ENABLE_INPUT_SYSTEM
                return "Input System Package (New)";
#elif ENABLE_LEGACY_INPUT_MANAGER
                return "Input Manager (Old)";
#else
                return "Unknown";
#endif
            }
        }

        private void Start()
        {
            Debug.Log($"[InputLab] Active Input Handling = {CurrentMode}");
        }
    }
}
