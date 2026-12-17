
# Healthcare Rule-Based Chatbot – Phase 2

## 1. Project Overview

This project implements a healthcare rule-based chatbot using Python.

The chatbot uses:
- Intent recognition
- A healthcare knowledge base
- First-Order Logic
- Unification
- Forward chaining
- Backward chaining
- Dialogue management
- Explanation facility

The system identifies patterns in user-reported symptoms using predefined facts and rules.

**Important:** This is an academic demonstration, not a medical diagnosis system.

## 2. Technologies Used

- Python 3
- Regular Expressions
- First-Order Logic
- Unification
- Forward Chaining
- Backward Chaining

No external AI API or cloud service is required.

## 3. Project Structure

```text
phase2/
├── main.py
├── dialogue.py
├── intent_recognition.py
├── knowledge_base.py
├── inference_engine.py
├── test_queries.py
├── test_results.txt
└── README.md
```

## 4. Features

1. Recognizes user intents.
2. Identifies emergency-related phrases.
3. Extracts supported symptoms.
4. Stores facts in a knowledge base.
5. Uses 20 predefined logical rules.
6. Performs unification.
7. Implements forward chaining.
8. Implements backward chaining.
9. Supports follow-up questions.
10. Explains inference results.

## 5. Installation and Execution

Python 3 is required.

Open a terminal in the phase2 directory.

Run the chatbot:

```bash
python main.py
```

Run the inference engine:

```bash
python inference_engine.py
```

Run the test queries:

```bash
python test_queries.py
```

## 6. Testing

Ten sample queries were tested.

The forward-chaining and backward-chaining implementations returned matching YES/NO results for all ten selected queries.

Detailed output is available in `test_results.txt`.

This agreement is a consistency check and does not independently establish complete logical correctness.

## 7. Offline Execution

The chatbot runs locally using Python.

It does not require:
- OpenAI API
- External AI services
- Internet connectivity during execution

## 8. Limitations

- The knowledge base contains predefined facts and rules.
- Only supported symptoms and phrases are recognized.
- It cannot provide medical diagnosis.
- An unproved rule does not establish that a patient is healthy.
- Emergency symptoms require professional medical attention.

## 9. Medical Disclaimer

This project is developed for academic purposes only.

It must not be used for medical diagnosis or treatment.

Anyone experiencing chest pain or breathing difficulty should seek emergency medical care immediately.

## 10. AI Assistance Declaration

AI tools were used for conceptual explanations, debugging assistance and documentation support.

The submitted implementation must be reviewed, understood and validated by the student.
## Team Members

- Gautam A — 1RF24IS035
- Aditi A Kushtagi — 1RF24IS008
