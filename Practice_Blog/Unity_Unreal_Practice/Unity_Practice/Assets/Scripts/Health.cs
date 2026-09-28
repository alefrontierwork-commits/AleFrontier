using UnityEngine;

public class Health : MonoBehaviour
{
    [SerializeField] private int maxHealth = 100;
    [SerializeField] private int currentHealth;

    public int CurrentHealth => currentHealth;

    private void Awake()
    {
        maxHealth = Mathf.Max(1, maxHealth);
        currentHealth = maxHealth;
    }

    public void TakeDamage(int amount)
    {
        if (amount <= 0 || currentHealth <= 0)
            return;

        currentHealth = Mathf.Max(0, currentHealth - amount);
        Debug.Log($"{name}: HP {currentHealth}/{maxHealth}", this);
    }

    [ContextMenu("Take 10 Damage (Play Mode)")]
    private void TakeTestDamage()
    {
        if (!Application.isPlaying)
        {
            Debug.Log("Enter Play Mode before testing.", this);
            return;
        }

        TakeDamage(10);
    }
}