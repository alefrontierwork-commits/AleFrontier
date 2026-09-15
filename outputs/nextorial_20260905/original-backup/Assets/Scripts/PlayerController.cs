using System.Collections;
using System.Collections.Generic;
using UnityEditorInternal;
using UnityEngine;

public class PlayerController : MonoBehaviour
{
    // Start is called before the first frame update
    [SerializeField] private float moveSpeed = 5f;

    private const float MinX = -8f;
    private const float MaxX = 8f;
    private const float MinY = -4.5f;
    private const float MaxY = 4.5f;

    void Start()
    {
        
    }

    // Update is called once per frame
    void Update()
    {
        float horizontalInput = Input.GetAxis("Horizontal");
        float verticalInput = Input.GetAxis("Vertical");

        Vector3 movement = new Vector3(horizontalInput, verticalInput, 0f);
        transform.Translate(movement * moveSpeed * Time.deltaTime, Space.World);

        Vector3 position = transform.position;
        position.x = Mathf.Clamp(position.x, MinX, MaxX);
        position.y = Mathf.Clamp(position.y, MinY, MaxY);
        transform.position = position;

        if(Input.GetKeyDown(KeyCode.I))
        {
            foreach(KeyValuePair<string, int> item in Inventory.items)
            {
                Debug.Log($"{item.Key}: {item.Value}");
            }
        }
    }

}
