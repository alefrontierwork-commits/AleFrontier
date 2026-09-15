using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class Entity : MonoBehaviour
{
    // Start is called before the first frame update

    public int hp = 100;

    public virtual void TakeDamage(int damage)
    {
        hp = Mathf.Max(0, hp - damage);
        Debug.Log($"{gameObject.name} HP: {hp}");

        if (hp <= 0)
        {
            Die();
        }
    }

    // Update is called once per frame
    protected virtual void Die()
    {
        Destroy(gameObject);
    }
}
