using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class InputAxisLogger: MonoBehaviour
{
    // Start is called before the first frame update
    private const float InputThreshold = 0.01f;

    // Update is called once per frame
    void Update()
    {
        float horizontalInput = Input.GetAxis("Horizontal");
        float verticalInput = Input.GetAxis("Vertical");

        // Debug.Log("Horizontal: " + horizontal + ", Vertical" + vertical);

        if(Mathf.Abs(horizontalInput) < InputThreshold || Mathf.Abs(verticalInput) >  InputThreshold)
        {
            Debug.Log($"Horizontal: {horizontalInput}, Vertical: {verticalInput}");
        }


        if(Input.GetKeyDown(KeyCode.Space))
        {
            Debug.Log("스페이스바를 눌렀습니다.");
        }
    }
}
