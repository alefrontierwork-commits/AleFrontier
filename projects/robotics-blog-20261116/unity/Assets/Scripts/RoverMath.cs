using System;
using UnityEngine;

public static class RoverMath
{
    public static void Step(ref Vector2 position, ref float headingRadians,
        float leftMetersPerSecond, float rightMetersPerSecond, float wheelBaseMeters, float deltaSeconds)
    {
        if (float.IsNaN(leftMetersPerSecond) || float.IsNaN(rightMetersPerSecond)
            || float.IsNaN(wheelBaseMeters) || float.IsNaN(deltaSeconds) || float.IsNaN(headingRadians)
            || float.IsInfinity(leftMetersPerSecond) || float.IsInfinity(rightMetersPerSecond)
            || float.IsInfinity(wheelBaseMeters) || float.IsInfinity(deltaSeconds) || float.IsInfinity(headingRadians)
            || wheelBaseMeters <= 0 || deltaSeconds < 0)
            throw new ArgumentException("Invalid drive parameters");
        var speed = (leftMetersPerSecond + rightMetersPerSecond) / 2f;
        var angularSpeed = (rightMetersPerSecond - leftMetersPerSecond) / wheelBaseMeters;
        var middle = headingRadians + angularSpeed * deltaSeconds / 2f;
        position += new Vector2(Mathf.Cos(middle), Mathf.Sin(middle)) * speed * deltaSeconds;
        headingRadians += angularSpeed * deltaSeconds;
    }
}
