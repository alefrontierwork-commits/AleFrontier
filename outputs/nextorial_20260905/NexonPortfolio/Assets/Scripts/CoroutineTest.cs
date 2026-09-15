using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class CoroutineTest : MonoBehaviour
{
    // Start is called before the first frame update

    private const float LogIntervalSeconds = 1f;

    private void Start()
    {
        StartCoroutine(LogEverySecond());
    }

    // Update is called once per frame
    private IEnumerator LogEverySecond()
    {
        while (true)
        {
            Debug.Log("1ÃÊ °æ°ú");
            yield return new WaitForSeconds(LogIntervalSeconds);
        }
    }
}
