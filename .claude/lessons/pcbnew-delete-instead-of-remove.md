When a pcbnew script clears a board, use `board.Delete(item)`, because `board.Remove(item)` can crash Python (exit 139) without saving.

- The crash prints nothing useful and leaves the old board file in place, so later checks silently run on the old board. Check the exit code.
- Also reuse nets with `board.FindNet(name)` instead of adding them again.
