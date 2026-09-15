using System.Collections;
using System.Collections.Generic;
using System.Data.Common;
using UnityEngine;

public class InheritancePractice : MonoBehaviour
{
    // Start is called before the first frame update
    private void Start()
    {
        Animal dog = new Dog
        {
            name = "강아지"
        };
        dog.MakeSound();

        Animal cat = new Cat
        {
            name = "고양이"
        };
        cat.MakeSound();
    }
}

public class Animal
{
    public string name {  get; set; }

    public virtual void MakeSound()
    {
        Debug.Log($"{name}이 일반적인 소리를 냅니다.");
    }
}

public class Dog : Animal
{
    public override void MakeSound()
    {
        Debug.Log($"{name}: 멍멍");
    }
}

public class Cat : Animal
{
    public override void MakeSound()
    {
        Debug.Log($"{name}: 야옹");
    }
}

