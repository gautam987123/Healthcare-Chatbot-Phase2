import re

INTENTS = {
    "emergency": [
        "chest pain", "pain chest", "pain in my chest",
        "difficulty breathing", "cannot breathe",
        "shortness of breath", "trouble breathing",
        "severe bleeding", "unconscious"
    ],
    "symptom_report": [
        "i have", "i am experiencing", "suffering from",
        "feeling", "my symptoms"
    ],
    "symptom_information": [
        "what is", "meaning of", "symptoms of",
        "tell me about", "explain"
    ],
    "medical_guidance": [
        "what should i do", "how to treat",
        "home care", "when to see a doctor",
        "medical advice"
    ],
    "explanation": [
        "why", "how did you conclude",
        "explain your answer", "reason"
    ]
}


def recognize_intent(message):
    message = message.lower().strip()

    for intent, keywords in INTENTS.items():
        for keyword in keywords:
            if re.search(r"\b" + re.escape(keyword) + r"\b", message):
                return intent

    return "unknown"


if __name__ == "__main__":
    tests = [
        "I have fever and cough",
        "What is fever?",
        "What should I do?",
        "I have chest pain",
        "I have pain chest",
        "I have difficulty breathing",
        "Why did you give this answer?",
        "Tell me a joke"
    ]

    for question in tests:
        print(question, "->", recognize_intent(question))
