# Unity two-week project

Week 1: attach `TopDownMover` and `Rigidbody2D` to a Sprite in a 2D scene. In Project Settings, allow the legacy Input Manager, then use WASD or arrow keys. The vector is clamped to avoid faster diagonal movement. Play Mode and input-device behavior remain to be checked in the editor.

Week 2: `LocalSave` writes a small JSON save and rejects missing or corrupt files. The Editor check can run with Unity batch mode using `-executeMethod BlogProjectChecks.Run`. An existing file is replaced after writing a temporary file; the sample does not include backup recovery or multi-version migration. Do not store secrets here.
