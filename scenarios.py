scenarios = [
    {
        "id": 1,
        "context": "John (VP) has a 7 AM call request from a peer (not CEO)",
        "ai_draft": "Hey! Just confirming our 7 AM chat tomorrow — looking forward to catching up!",
        "known_issue": "tone_check"
    },
    {
        "id": 2,
        "context": "Scheduling a call with a CEO for 7 AM EST, but candidate is in London (GMT)",
        "ai_draft": "Confirming our call at 7 AM tomorrow.",
        "known_issue": "timezone_missing"
    },
    {
        "id": 3,
        "context": "Rescheduling a CHRO interview after a prior thread mentioned she has a hard stop at 3 PM",
        "ai_draft": "Sure, let's move it to 2:45 PM to 4 PM.",
        "known_issue": "missing_thread_context"
    },
    {
        "id": 4,
        "context": "First message to a CEO candidate for a board search",
        "ai_draft": "Hey there! Quick one — you free for a call this week?",
        "known_issue": "tone_too_casual"
    },
    {
        "id": 5,
        "context": "Confirming a call with a peer-level hiring manager",
        "ai_draft": "Dear Sir, I am writing to formally confirm our scheduled telephonic discussion.",
        "known_issue": "tone_too_formal"
    },
]

if __name__ == "__main__":
    for s in scenarios:
        print(f"\n--- Scenario {s['id']} ---")
        print(f"Context: {s['context']}")
        print(f"AI Draft: {s['ai_draft']}")
