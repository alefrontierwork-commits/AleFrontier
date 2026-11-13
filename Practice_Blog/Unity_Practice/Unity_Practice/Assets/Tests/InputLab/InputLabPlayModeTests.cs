using System.Collections;
using System.Collections.Generic;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.TestTools;
#if UNITY_EDITOR
using UnityEditor.SceneManagement;
using UnityEngine.SceneManagement;
#endif

namespace AleFrontier.InputLab.Tests
{
    /// <summary>
    /// 블로그 실습(InputLab)의 주장들을 Play Mode에서 확인한다.
    /// 키 입력은 InputTestFixture의 가상 키보드로 넣는다.
    /// </summary>
    public class InputLabPlayModeTests : InputTestFixture
    {
        private readonly List<GameObject> spawned = new List<GameObject>();

        public override void TearDown()
        {
            foreach (GameObject go in spawned)
            {
                if (go != null) Object.Destroy(go);
            }
            spawned.Clear();
            base.TearDown();
        }

        private T Spawn<T>(System.Action<T> beforeEnable = null) where T : Component
        {
            GameObject go = new GameObject(typeof(T).Name);
            go.SetActive(false);
            T component = go.AddComponent<T>();
            beforeEnable?.Invoke(component);
            go.SetActive(true);
            spawned.Add(go);
            return component;
        }

        [UnityTest]
        public IEnumerator ReportsActiveInputHandling()
        {
            LogAssert.Expect(LogType.Log, $"[InputLab] Active Input Handling = {InputModeReporter.CurrentMode}");
            Spawn<InputModeReporter>();
            yield return null;
            Debug.Log($"[InputLab-Test] CurrentMode={InputModeReporter.CurrentMode}");
        }

#if !ENABLE_LEGACY_INPUT_MANAGER
        [UnityTest]
        public IEnumerator OldInputMover_WhenOnlyNewInputSystemActive_ThrowsInvalidOperationException()
        {
            var messages = new List<string>();
            Application.LogCallback capture = (condition, stackTrace, type) =>
            {
                if (type == LogType.Exception) messages.Add(condition);
            };

            LogAssert.ignoreFailingMessages = true;
            Application.logMessageReceived += capture;
            OldInputMover mover = Spawn<OldInputMover>();
            yield return null;
            yield return null;
            Application.logMessageReceived -= capture;
            Object.Destroy(mover.gameObject);
            yield return null;
            LogAssert.ignoreFailingMessages = false;

            string error = messages.FirstOrDefault(m => m.Contains("InvalidOperationException"));
            Assert.IsNotNull(error, "UnityEngine.Input 호출에서 InvalidOperationException이 나야 한다.");
            StringAssert.Contains("UnityEngine.Input", error);
            Debug.Log($"[InputLab-Test] Captured exception: {error}");
        }
#else
        [UnityTest]
        public IEnumerator OldInputMover_WhenLegacyInputEnabled_RunsWithoutException()
        {
            OldInputMover mover = Spawn<OldInputMover>();
            Vector3 start = mover.transform.position;
            yield return null;
            yield return null;
            LogAssert.NoUnexpectedReceived();
            Assert.AreEqual(start, mover.transform.position, "키를 누르지 않았으므로 제자리여야 한다.");
            Debug.Log("[InputLab-Test] OldInputMover ran without exception (legacy input enabled).");
        }
#endif

        [UnityTest]
        public IEnumerator NewInputMover_PressD_MovesRight()
        {
            Keyboard keyboard = InputSystem.AddDevice<Keyboard>();
            NewInputMover mover = Spawn<NewInputMover>();
            float startX = mover.transform.position.x;

            Press(keyboard.dKey);
            for (int i = 0; i < 10; i++) yield return null;
            Release(keyboard.dKey);

            Assert.Greater(mover.transform.position.x, startX, "D 키를 누르면 오른쪽(+X)으로 이동해야 한다.");
            Debug.Log($"[InputLab-Test] NewInputMover moved x {startX} -> {mover.transform.position.x}");
        }

        [UnityTest]
        public IEnumerator ActionInputMover_Enabled_PressW_MovesForward()
        {
            Keyboard keyboard = InputSystem.AddDevice<Keyboard>();
            ActionInputMover mover = Spawn<ActionInputMover>(m => m.EnableActionOnStart = true);
            Assert.IsTrue(mover.IsActionEnabled);
            float startZ = mover.transform.position.z;

            Press(keyboard.wKey);
            for (int i = 0; i < 10; i++) yield return null;
            Release(keyboard.wKey);

            Assert.Greater(mover.transform.position.z, startZ, "W 키를 누르면 앞쪽(+Z)으로 이동해야 한다.");
            Debug.Log($"[InputLab-Test] ActionInputMover(enabled) moved z {startZ} -> {mover.transform.position.z}");
        }

        [UnityTest]
        public IEnumerator ActionInputMover_NotEnabled_PressW_DoesNotMoveAndNoError()
        {
            Keyboard keyboard = InputSystem.AddDevice<Keyboard>();
            LogAssert.Expect(LogType.Log, "[InputLab] Move Action enabled = False");
            ActionInputMover mover = Spawn<ActionInputMover>(m => m.EnableActionOnStart = false);
            Assert.IsFalse(mover.IsActionEnabled);
            Vector3 start = mover.transform.position;

            Press(keyboard.wKey);
            for (int i = 0; i < 10; i++) yield return null;
            Release(keyboard.wKey);

            Assert.AreEqual(start, mover.transform.position, "Action이 비활성이면 키를 눌러도 움직이지 않아야 한다.");
            LogAssert.NoUnexpectedReceived();
            Debug.Log("[InputLab-Test] ActionInputMover(not enabled) did not move and logged no error.");
        }

#if UNITY_EDITOR
        [UnityTest]
        public IEnumerator InputLabScene_HasPlayerWithExpectedComponents()
        {
            LogAssert.ignoreFailingMessages = true; // 장면의 OldInputMover가 New 전용 설정에서 예외를 낸다.
            yield return EditorSceneManager.LoadSceneAsyncInPlayMode(
                "Assets/Scenes/InputLab.unity", new LoadSceneParameters(LoadSceneMode.Single));
            yield return null;

            GameObject player = GameObject.Find("Player");
            Assert.IsNotNull(player, "InputLab 장면에 Player 오브젝트가 있어야 한다.");
            Assert.IsNotNull(player.GetComponent<InputModeReporter>());
            Assert.IsTrue(player.GetComponent<OldInputMover>().enabled, "시작 상태는 OldInputMover만 켜져 있다.");
            Assert.IsFalse(player.GetComponent<NewInputMover>().enabled);
            Assert.IsFalse(player.GetComponent<ActionInputMover>().enabled);
            player.GetComponent<OldInputMover>().enabled = false;
            yield return null;
            LogAssert.ignoreFailingMessages = false;
        }
#endif
    }
}
