using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class Monster : Entity
{
    // Start is called before the first frame update

    [SerializeField] private int contactDamage = 10;
    public int ContactDamage => contactDamage;
    protected override void Die()
    {
        Debug.Log($"{gameObject.name} 처치");
        base.Die();
    }

}
