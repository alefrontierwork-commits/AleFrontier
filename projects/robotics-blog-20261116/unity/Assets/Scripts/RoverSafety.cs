using System;
using UnityEngine;

public sealed class RoverSafety
{
    public bool EmergencyStopLatched { get; private set; }

    public Vector2 Apply(float left, float right, float commandAgeSeconds, float obstacleMeters,
        bool emergencyStop, float speedLimit = 1f, float timeoutSeconds = 0.5f, float stopDistanceMeters = 0.4f)
    {
        if (float.IsNaN(left) || float.IsNaN(right) || float.IsNaN(commandAgeSeconds) || float.IsNaN(obstacleMeters)
            || float.IsInfinity(left) || float.IsInfinity(right) || float.IsInfinity(commandAgeSeconds) || float.IsInfinity(obstacleMeters)
            || commandAgeSeconds < 0 || obstacleMeters < 0 || speedLimit <= 0 || timeoutSeconds <= 0 || stopDistanceMeters <= 0)
            throw new ArgumentException("Invalid safety inputs");
        if (emergencyStop) EmergencyStopLatched = true;
        if (EmergencyStopLatched || commandAgeSeconds > timeoutSeconds || obstacleMeters < stopDistanceMeters)
            return Vector2.zero;
        return new Vector2(Mathf.Clamp(left, -speedLimit, speedLimit), Mathf.Clamp(right, -speedLimit, speedLimit));
    }

    public bool Reset(float obstacleMeters, float left, float right, float stopDistanceMeters = 0.4f)
    {
        if (float.IsNaN(obstacleMeters) || float.IsInfinity(obstacleMeters)
            || obstacleMeters < stopDistanceMeters || left != 0 || right != 0) return false;
        EmergencyStopLatched = false;
        return true;
    }
}
