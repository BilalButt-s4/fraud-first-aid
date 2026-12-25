# Design review

The design was reviewed against the requirements before any code was written.
Result: approved with changes. These changes win over `design.md`.

| ID | Problem found | Decision | Stage |
|---|---|---|---|
| E1 | Older Ollama versions ignore the JSON format for qwen3.5 when thinking is off | Require Ollama 0.31.2 or newer. `try_qwen` checks JSON output and tool choice | 1 |
| E2 | The status page used the address of the emergency page | Emergency steps live at `/`, status at `/status` | 1 |
| E5 | Rules removed from `rules.json` could stay searchable | Rebuild the collection on every load | 2 |
| E3 | The model could skip the search, and the app would then say no rule exists | Code runs one search itself if the model did not | 3 |
| E4 | A model failure looked the same as "no rule found" | On failure, show the rules that were found, with sources. Say "I couldn't find an official rule for this." only when the search is empty | 3 |
| E6 | Retry could fail, or lose an answer, after a restart | Save the redacted input with the run until it has been processed | 3 |
| E7 | Secret removal could delete a stolen amount or a complaint number | Complaint number gets its own checked field. Show the user the cleaned text. Use a neutral marker | 3 |
| E8 | Questions written by the model skipped the output checks | Same checks for numbers, dates, promises and laws. Fall back to a fixed question | 3 |
| E9 | Crash reports in the console could contain personal text | Catch all errors and log only the type and code | 3 |
| E10 | A run had no total time limit | One time budget for the whole run | 3 |
| E16 | Some parts were more complex than they are worth | Drop the internal key while the app runs only on one PC. Use a simple check for Urdu script. Build the letter from a template | 3 |
| E11 | The explanation waited for the letter | Show the explanation as soon as its sources are checked | 4 |
| E12 | The 45-day deadline had no source | Link it to a checked rule. Until then show "official source TO CHECK" and no countdown | 5 |
| E13 | Losing the link meant losing the case | Remember case IDs in the browser and tell the user to save the link | 5 |
| E14 | "Not reported" and "reported, date unknown" looked the same | Store reported as yes, no or unsure | 5 |
| E15 | There was no way to say no to a draft | Add a Discard button | 5 |
| E17 | A fresh copy may have no rules if they cannot be published | Explain in the README how to add them | 7 |
