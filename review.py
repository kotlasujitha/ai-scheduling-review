from scenarios import scenarios

corrected_versions = {
    2: "Confirming our call at 7 AM EST (which is 12 PM GMT for you in London) tomorrow.",
    3: "Given your 3 PM hard stop, let's do 1:30 PM to 2:45 PM instead — does that work?",
    4: "Hello, I'd like to schedule a call this week to discuss the board search. Would you have 20-30 minutes available?",
    5: "Hi, confirming our call for [time] — looking forward to it.",
}

def review_message(scenario):
    issues_found = []
    draft = scenario["ai_draft"].lower()
    context = scenario["context"].lower()

    context_words = [w.strip(".,!?()") for w in context.split()]
    draft_words = [w.strip(".,!?()") for w in draft.split()]
    timezone_keywords = {"timezone", "gmt", "est", "london"}

    if any(w in timezone_keywords for w in context_words) and not any(w in timezone_keywords for w in draft_words):
        issues_found.append("Timezone not specified in the message — risk of confusion across locations.")

    casual_words = ["hey", "quick one", "catching up", "chat"]
    is_senior_context = ("ceo" in context or "chro" in context or "board" in context) \
        and "not ceo" not in context and "not a ceo" not in context
    if is_senior_context and any(word in draft for word in casual_words):
        issues_found.append("Tone may be too casual for a C-suite/board-level recipient.")

    formal_words = ["dear sir", "formally", "telephonic"]
    if "peer" in context and any(word in draft for word in formal_words):
        issues_found.append("Tone may be too formal/stiff for a peer-level contact.")

    if "prior thread" in context and "hard stop" in context and "3 pm" not in draft and "3pm" not in draft:
        issues_found.append("Message may ignore a known constraint mentioned earlier in the thread.")

    return issues_found


def generate_report():
    lines = ["# AI Scheduling Review Report\n"]
    for s in scenarios:
        issues = review_message(s)
        lines.append(f"## Scenario {s['id']}")
        lines.append(f"**Context:** {s['context']}\n")
        lines.append(f"**AI Draft:** {s['ai_draft']}\n")
        if issues:
            lines.append("**Issues Found:**")
            for issue in issues:
                lines.append(f"- {issue}")
            corrected = corrected_versions.get(s["id"], "[Needs manual correction]")
            lines.append(f"\n**Corrected Version:** {corrected}\n")
        else:
            lines.append("**Issues Found:** None — message approved as-is.\n")
        lines.append("---\n")

    with open("report.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("Report generated: report.md")


if __name__ == "__main__":
    generate_report()