
import re
from intent_recognition import recognize_intent
from inference_engine import backward_chain


class HealthcareChatbot:

    def __init__(self):
        self.patient_id = "patient1"
        self.conversation_history = []
        self.pending_question = False
        self.last_proof = []
        self.symptoms = []
        self.session_facts = []

    def detect_emergency(self, message):
        patterns = [
            r"chest.*pain",
            r"pain.*chest",
            r"difficulty breathing",
            r"breathing difficulty",
            r"shortness of breath",
            r"trouble breathing",
            r"cannot breathe",
            r"can't breathe",
            r"unable to breathe"
        ]
        return any(re.search(p, message) for p in patterns)

    def extract_symptoms(self, message):
        patterns = {
            "fever": r"\bfever\b",
            "cough": r"\bcough\b",
            "sore_throat": r"sore throat|throat pain",
            "headache": r"\bheadache\b|head pain",
            "fatigue": r"\bfatigue\b|\btired\b",
            "sneezing": r"\bsneezing\b|\bsneeze\b",
            "runny_nose": r"runny nose|nose running"
        }

        return [
            symptom for symptom, pattern in patterns.items()
            if re.search(pattern, message)
        ]

    def respond(self, message):
        message = message.lower().strip()
        self.conversation_history.append(message)

        # Emergency detection
        if self.detect_emergency(message):
            self.pending_question = False
            self.last_proof = [
                "Emergency phrase detected.",
                "Emergency safety response activated."
            ]
            return (
                "WARNING: Chest pain or breathing difficulty can be serious. "
                "Seek emergency medical care immediately. "
                "Do not wait for this chatbot."
            )

        intent = recognize_intent(message)

        # Explanation
        if intent == "explanation":
            if self.last_proof:
                return "Explanation:\n" + "\n".join(self.last_proof)
            return "No previous inference is available."

        # Symptom information
        if intent == "symptom_information":
            if "fever" in message:
                return "Fever is a temporary rise in body temperature."
            if "cough" in message:
                return "A cough is a reflex that helps clear the airways."
            if "headache" in message:
                return "A headache is pain or discomfort in the head."
            return "Which symptom would you like information about?"

        # Extract symptoms
        detected = self.extract_symptoms(message)

        if detected:
            self.symptoms = list(set(self.symptoms + detected))
            self.pending_question = False

            for symptom in self.symptoms:
                fact = ("has_symptom", self.patient_id, symptom)
                if fact not in self.session_facts:
                    self.session_facts.append(fact)

            query = ("symptom_group", self.patient_id, "flu_like")

            result, proof = backward_chain(
                query,
                known_facts=self.session_facts
            )

            if result:
                self.last_proof = proof
                return (
                    "Your reported symptoms match the chatbot's "
                    "flu-like symptom pattern.\n"
                    "This is a rule-based pattern, NOT a medical diagnosis."
                )

            self.last_proof = [
                "Query checked: " + str(query),
                "No matching facts or rules were found.",
                "Backward chaining returned NO."
            ]

            return (
                "No matching symptom pattern was found in the "
                "knowledge base. This does not rule out any illness."
            )

        # Follow-up question
        if self.pending_question:
            return (
                "I could not identify a recognized symptom. "
                "Please describe what you are experiencing."
            )

        # Emergency intent
        if intent == "emergency":
            self.last_proof = [
                "Emergency intent detected.",
                "Emergency safety response activated."
            ]
            return "WARNING: Seek emergency medical care immediately."

        # Symptom report
        if intent == "symptom_report":
            self.pending_question = True
            return "Which symptoms are you experiencing? Please list them."

        # Medical guidance
        if intent == "medical_guidance":
            return (
                "Please describe your symptoms and how long "
                "you have experienced them. Seek medical attention "
                "for severe or worsening symptoms."
            )

        return (
            "I'm designed to answer healthcare-related questions. "
            "Please ask me about symptoms or health information."
        )


if __name__ == "__main__":
    bot = HealthcareChatbot()

    print("=" * 45)
    print("       HEALTHCARE RULE-BASED CHATBOT")
    print("=" * 45)
    print("Ask health-related questions.")
    print("Type 'exit' to quit.")

    while True:
        message = input("\nYou: ")

        if message.lower().strip() == "exit":
            print("Bot: Goodbye!")
            break

        print("Bot:", bot.respond(message))
