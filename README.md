# AI Scheduling Review Assistant

A rule-based review system that simulates the human judgment layer needed to catch errors in AI-generated scheduling messages before they reach high-stakes recipients (executives, board members, etc.).

## Why I built this

Inspired by real-world scheduling coordination challenges — where a single tone, timezone, or context error in an AI-drafted message can derail a high-stakes interaction. This project demonstrates the review/QA process: catching subtle errors that automated systems miss.

## What it does

- Takes a set of AI-generated scheduling message drafts, each with a specific context (who it's for, seniority level, prior conversation history)
- Runs each draft through rule-based checks for:
  - Missing timezone information
  - Tone mismatches (too casual for C-suite, too formal for peers)
  - Dropped context from prior conversation threads
- Flags issues found and shows a corrected version
- Generates a clean report (`report.md`) summarizing all scenarios

## Files

- `scenarios.py` — mock AI-generated scheduling drafts with embedded context
- `review.py` — the review/QA logic that checks each draft and generates the report
- `report.md` — output report showing before/after for each scenario

## Example output

**Context:** Scheduling a call with a CEO for 7 AM EST, but candidate is in London (GMT)
**AI Draft:** "Confirming our call at 7 AM tomorrow."
**Issue Found:** Timezone not specified — risk of confusion across locations.
**Corrected Version:** "Confirming our call at 7 AM EST (12 PM GMT for you in London) tomorrow."

## How to run

```bash
python review.py
```

This generates `report.md` with all scenarios and their review results.

## What I learned

Building this reinforced how much subtle judgment goes into reviewing AI output — small wording or context misses (like a dropped timezone or wrong tone) can matter a lot in high-stakes communication. It also highlighted that rule-based systems need careful tuning to avoid false positives (e.g., my first version of this flagged "request" as a timezone mention because it contains "est" — since fixed to check whole words only).
