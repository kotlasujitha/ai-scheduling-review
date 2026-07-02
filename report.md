# AI Scheduling Review Report

## Scenario 1
**Context:** John (VP) has a 7 AM call request from a peer (not CEO)

**AI Draft:** Hey! Just confirming our 7 AM chat tomorrow — looking forward to catching up!

**Issues Found:** None — message approved as-is.

---

## Scenario 2
**Context:** Scheduling a call with a CEO for 7 AM EST, but candidate is in London (GMT)

**AI Draft:** Confirming our call at 7 AM tomorrow.

**Issues Found:**
- Timezone not specified in the message — risk of confusion across locations.

**Corrected Version:** Confirming our call at 7 AM EST (which is 12 PM GMT for you in London) tomorrow.

---

## Scenario 3
**Context:** Rescheduling a CHRO interview after a prior thread mentioned she has a hard stop at 3 PM

**AI Draft:** Sure, let's move it to 2:45 PM to 4 PM.

**Issues Found:**
- Message may ignore a known constraint mentioned earlier in the thread.

**Corrected Version:** Given your 3 PM hard stop, let's do 1:30 PM to 2:45 PM instead — does that work?

---

## Scenario 4
**Context:** First message to a CEO candidate for a board search

**AI Draft:** Hey there! Quick one — you free for a call this week?

**Issues Found:**
- Tone may be too casual for a C-suite/board-level recipient.

**Corrected Version:** Hello, I'd like to schedule a call this week to discuss the board search. Would you have 20-30 minutes available?

---

## Scenario 5
**Context:** Confirming a call with a peer-level hiring manager

**AI Draft:** Dear Sir, I am writing to formally confirm our scheduled telephonic discussion.

**Issues Found:**
- Tone may be too formal/stiff for a peer-level contact.

**Corrected Version:** Hi, confirming our call for [time] — looking forward to it.

---
