---
slug: check-results
title: Check results and update the private record
steps:
- description: Confirm the game is final and check every leg against the final stats. Use check-results.
  agent_slug: results-checker
  format_guide: "Table: leg, final number, won, lost or void. Then the builder result."
- description: Add the result to results/track_record.csv, including picks that lost or were not bet. Use keep-a-record.
  agent_slug: results-checker
  format_guide: "The row that was added."
- description: Run the record command and compare wins with what the model expected.
  agent_slug: results-checker
  format_guide: "Games, builders, won, expected. Say when there are too few games to judge."
---

# Check results and update the private record

**Ask for it like this:** "Run `tasks/check-results/TASK.md` for last night's games."

The record stays in `results/`, which is never uploaded.
