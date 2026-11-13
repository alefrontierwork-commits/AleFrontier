# Virtual rover obstacle sensor in Unreal Engine 5.8

Week 1: `RobotObstacleSensor` casts a forward Visibility-channel line every tick and exposes the last measured distance in centimeters. An obstacle closer than 40 cm calls `TriggerEmergencyStop` on the first player's `RobotStopController`.

Week 2: `RobotStopController` latches emergency stop and can show a UMG widget when `StopWidgetClass` is assigned in a Blueprint child. `TryResetEmergencyStop` refuses reset while an obstacle remains close. The game must use that controller and all movement code must check `IsEmergencyStopped()` before applying motion; this sample does not yet include a moving pawn.

The C++ module can be compiled locally. A Blueprint widget, a level with collision, Play Mode observation, and packaged build are separate checks. Unreal uses centimeters while the Python and Unity examples use meters; convert 40 cm to 0.4 m when comparing results.
