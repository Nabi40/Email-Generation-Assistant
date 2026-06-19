def advanced_prompt(intent: str, facts: list[str], tone: str) -> str:
    facts_text = "\n".join([f"- {fact}" for fact in facts])

    return f"""
You are a professional business email writing assistant.

Advanced prompting technique used:
Role-playing + few-shot prompting + structured output rules.

Your task:
Write a professional email using the user's intent, facts, and tone.

Rules:
1. Include every key fact naturally.
2. Use the requested tone.
3. Use a clear subject line.
4. Include greeting, body, and closing.
5. Do not invent facts.
6. Keep the email concise and professional.

Example:
Intent: Follow up after meeting
Facts:
- Met yesterday about website redesign
- Client asked for timeline
- Proposal will be sent Friday
Tone: formal

Output:
Subject: Follow-Up on Website Redesign Discussion

Dear [Recipient],

Thank you for taking the time to meet yesterday to discuss the website redesign project. As discussed, you requested a clear project timeline, and I will include that in the proposal.

I will send the complete proposal by Friday for your review.

Best regards,
[Your Name]

Now generate the email.

Intent: {intent}
Facts:
{facts_text}
Tone: {tone}

Email:
"""


def basic_prompt(intent: str, facts: list[str], tone: str) -> str:
    facts_text = ", ".join(facts)

    return f"""
Write a {tone} professional email.

Intent: {intent}
Facts: {facts_text}
"""