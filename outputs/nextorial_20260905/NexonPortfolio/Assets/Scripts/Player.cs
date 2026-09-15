using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class Player : Entity
{
    // Start is called before the first frame update

    public int attackDamage = 20;
    public float attackRange = 1.5f;


    private void Update()
    {
        if(Input.GetKeyDown(KeyCode.Space))
        {
            Attack();
        }
    }

    private void Attack()
    {
        Collider2D[] targets = Physics2D.OverlapCircleAll(transform.position, attackRange);

        foreach(Collider2D target in targets)
        {
            if(!target.CompareTag("Monster"))
            {
                continue;
            }

            Monster monster = target.GetComponent<Monster>();

            if(monster != null)
            {
                monster.TakeDamage(attackDamage);
                return;
            }
        }

        Debug.Log("공격 범위 안에 몬스터가 없습니다.");
    }

    private void OnTriggerEnter2D(Collider2D other)
    {
        Monster monster = other.GetComponent<Monster>();

        if(monster == null)
        {
            return;
        }

        TakeDamage(monster.ContactDamage);
    }
    protected override void Die()
    {
        Debug.Log("플레이어가 사망했습니다.");
        base.Die();
    }

    private void OnDrawGizmosSelected()
    {
        Gizmos.color = Color.yellow;
        Gizmos.DrawWireSphere(transform.position, attackRange);
    }

}
