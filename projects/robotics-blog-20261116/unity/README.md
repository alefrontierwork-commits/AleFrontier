# Virtual two-wheel rover in Unity

Open `Assets/Scenes/RobotDemo.unity` with Unity 6000.3.24f1. The scene contains a visible rover cube and an obstacle. W/S commands forward/backward speed, A/D commands turning, Space latches emergency stop, and R resets it when the obstacle is clear. The sample uses Unity's legacy Input Manager; enable it in Player settings if needed. One Unity unit is treated as one meter for this teaching scene.

Week 1 centers on `RoverMath.Step` and differential-drive movement. Week 2 adds `RoverSafety` for stale commands, obstacle stop, and latched emergency stop. The Editor check exercises numerical logic, but actual Play Mode keyboard input and collision behavior must be verified separately.
