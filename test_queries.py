from inference_engine import backward_chain, forward_chain

queries = [
    ("symptom_group", "patient1", "flu_like"),
    ("symptom_group", "patient1", "cold_like"),
    ("symptom_group", "patient3", "cold_like"),
    ("symptom_group", "patient1", "possible_allergy"),
    ("symptom_group", "patient3", "possible_allergy"),
    ("symptom_group", "patient2", "possible_fatigue"),
    ("needs_urgent_attention", "patient2"),
    ("needs_urgent_attention", "patient4"),
    ("has_multiple_symptoms", "patient1"),
    ("symptom_group", "patient3", "flu_like")
]

forward_facts, explanations = forward_chain()

print("\n========== 10 QUERY TESTS ==========\n")

for i, query in enumerate(queries, 1):
    backward_result, proof = backward_chain(query)
    forward_result = query in forward_facts

    print("Query", i, ":", query)
    print("Backward chaining:", "YES" if backward_result else "NO")
    print("Forward chaining:", "YES" if forward_result else "NO")
    print("Agreement:", "PASS" if backward_result == forward_result else "FAIL")
    print("-----------------------------------")

