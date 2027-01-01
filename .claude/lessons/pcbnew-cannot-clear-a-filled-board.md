KiCad 10's Python module breaks when a script removes all parts from a loaded board that already has parts: later calls get bare `SwigPyObject`s.

- Seen as `'SwigPyObject' object has no attribute 'SetBoardThickness'`.
- Start from an empty board file, and do later steps in a new run that only adds things.
