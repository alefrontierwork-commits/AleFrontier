# Unreal two-week project

Week 1: Create a Blueprint child of `BlogDoor`, place it in a test level, and call `TryOpen` from the player interaction event. Pass `false` before key pickup and `true` after pickup. `IsOpen` is the state to drive a door animation. This source does not create Blueprint assets or a level automatically.

Week 2: Create a Widget Blueprint, assign it to `PauseWidgetClass` in a Blueprint child of `BlogPauseController`, and bind a resume button to `SetBlogPaused(false)`. Configure that controller in GameMode. Test pause and resume in Play in Editor and in a packaged build before claiming either behavior works.

The C++ classes are a project source example; Blueprint wiring, editor play, and packaging are separate verification gates.
