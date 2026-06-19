import json


SENSITIVE_KEYWORDS = [
    "refund",
    "billing",
    "legal",
    "lawsuit",
    "chargeback",
    "duplicate charge"
]


def should_escalate(user_message):

    text = user_message.lower()

    return any(
        keyword in text
        for keyword in SENSITIVE_KEYWORDS
    )


def generate_handoff(persona,
                     user_message,
                     retrieved_sources):

    handoff = {
        "persona": persona,
        "issue": user_message,
        "documents_used": retrieved_sources,
        "attempted_steps": [
            "Knowledge Base Retrieval",
            "Automated Response Generation"
        ],
        "recommendation":
            "Review account manually and contact customer."
    }

    return json.dumps(
        handoff,
        indent=4
    )