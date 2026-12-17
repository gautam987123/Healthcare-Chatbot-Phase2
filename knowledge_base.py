# Healthcare Chatbot - Phase 2 Knowledge Base

facts = [
    ("has_symptom", "patient1", "fever"),
    ("has_symptom", "patient1", "cough"),
    ("has_symptom", "patient1", "sore_throat"),

    ("has_symptom", "patient2", "headache"),
    ("has_symptom", "patient2", "fatigue"),

    ("has_symptom", "patient3", "sneezing"),
    ("has_symptom", "patient3", "runny_nose"),

    ("has_symptom", "patient4", "chest_pain"),
    ("has_symptom", "patient4", "breathing_difficulty"),
]

rules = []

rules = [
    # Symptom identification rules
    {
        "head": ("symptom_group", "?x", "flu_like"),
        "body": [
            ("has_symptom", "?x", "fever"),
            ("has_symptom", "?x", "cough")
        ]
    },
    {
        "head": ("symptom_group", "?x", "cold_like"),
        "body": [
            ("has_symptom", "?x", "sneezing"),
            ("has_symptom", "?x", "runny_nose")
        ]
    },
    {
        "head": ("symptom_group", "?x", "throat_irritation"),
        "body": [
            ("has_symptom", "?x", "sore_throat")
        ]
    },
    {
        "head": ("symptom_group", "?x", "possible_fatigue"),
        "body": [
            ("has_symptom", "?x", "fatigue"),
            ("has_symptom", "?x", "headache")
        ]
    },
    {
        "head": ("needs_urgent_attention", "?x"),
        "body": [
            ("has_symptom", "?x", "chest_pain")
        ]
    },
    {
        "head": ("needs_urgent_attention", "?x"),
        "body": [
            ("has_symptom", "?x", "breathing_difficulty")
        ]
    },
    {
        "head": ("has_symptom_combination", "?x", "fever_cough"),
        "body": [
            ("has_symptom", "?x", "fever"),
            ("has_symptom", "?x", "cough")
        ]
    },
    {
        "head": ("has_symptom_combination", "?x", "sneezing_runny_nose"),
        "body": [
            ("has_symptom", "?x", "sneezing"),
            ("has_symptom", "?x", "runny_nose")
        ]
    },
    {
        "head": ("general_advice", "?x", "rest"),
        "body": [
            ("has_symptom", "?x", "fatigue")
        ]
    },
    {
        "head": ("general_advice", "?x", "medical_evaluation"),
        "body": [
            ("needs_urgent_attention", "?x")
        ]
    },
    {
        "head": ("general_advice", "?x", "hydration"),
        "body": [
            ("has_symptom", "?x", "fever")
        ]
    },
    {
        "head": ("general_advice", "?x", "monitor_symptoms"),
        "body": [
            ("has_symptom", "?x", "cough")
        ]
    },
    {
        "head": ("has_multiple_symptoms", "?x"),
        "body": [
            ("has_symptom", "?x", "fever"),
            ("has_symptom", "?x", "sore_throat")
        ]
    },
    {
        "head": ("general_advice", "?x", "consult_doctor"),
        "body": [
            ("has_symptom", "?x", "headache"),
            ("has_symptom", "?x", "fatigue")
        ]
    },
    {
        "head": ("symptom_group", "?x", "upper_respiratory"),
        "body": [
            ("has_symptom", "?x", "cough"),
            ("has_symptom", "?x", "sore_throat")
        ]
    },
    {
        "head": ("general_advice", "?x", "avoid_smoke"),
        "body": [
            ("has_symptom", "?x", "cough")
        ]
    },
    {
        "head": ("general_advice", "?x", "seek_emergency_help"),
        "body": [
            ("has_symptom", "?x", "chest_pain"),
            ("has_symptom", "?x", "breathing_difficulty")
        ]
    },
    {
        "head": ("symptom_group", "?x", "possible_allergy"),
        "body": [
            ("has_symptom", "?x", "sneezing"),
            ("has_symptom", "?x", "runny_nose")
        ]
    },
    {
        "head": ("general_advice", "?x", "track_temperature"),
        "body": [
            ("has_symptom", "?x", "fever")
        ]
    },
    {
        "head": ("general_advice", "?x", "seek_medical_advice"),
        "body": [
            ("has_symptom", "?x", "sore_throat"),
            ("has_symptom", "?x", "fever")
        ]
    }
]
