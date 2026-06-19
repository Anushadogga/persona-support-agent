def classify_persona(user_message):

    text = user_message.lower()
    

    executive_words = [
        "business",
        "impact",
        "operations",
        "timeline",
        "roi",
        "resolved",
        "resolution"
    ]

    technical_words = [
        "api",
        "authentication",
        "token",
        "database",
        "error",
        "log",
        "config"
    ]

    frustrated_words = [
    "nothing works",
    "urgent",
    "frustrated",
    "hour",
    "angry",
    "!",
    "refund",
    "demand",
    "duplicate charge",
    "duplicate charges"
]

    # Check executive first
    if any(word in text for word in executive_words):
        return {
            "persona": "Business Executive",
            "confidence": 0.90,
            "reasoning": "Business impact language detected."
        }

    if any(word in text for word in technical_words):
        return {
            "persona": "Technical Expert",
            "confidence": 0.90,
            "reasoning": "Technical terminology detected."
        }

    if any(word in text for word in frustrated_words):
        print("Matched frustrated")
        return {
            "persona": "Frustrated User",
            "confidence": 0.90,
            "reasoning": "Emotional or urgent language detected."
        }

    return {
        "persona": "Technical Expert",
        "confidence": 0.50,
        "reasoning": "Default classification."
    }

if __name__ == "__main__":
    test_message = input("Enter message: ")
    result = classify_persona(test_message)

    print("\nDetected Persona:")
    print(result)