using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class VectorMovementTest : MonoBehaviour
{
    // Start is called before the first frame update
    [SerializeField] private float moveSpeed = 3f;
    [SerializeField] private bool useTranslate = true;

    // Update is called once per frame
    void Update()
    {
        float horizontalInput = Input.GetAxis("Horizontal");
        float verticalInput = Input.GetAxis("Vertical");

        Vector3 movement = new Vector3(horizontalInput, verticalInput, 0f);
        movement *= moveSpeed * Time.deltaTime;

        if(useTranslate)
        {
            transform.Translate(movement, Space.World);
        }
        else
        {
            transform.position += movement;
        }

    }
}
