from knowledge_base import facts, rules


def is_variable(value):
    return isinstance(value, str) and value.startswith("?")


def substitute(expression, substitutions):
    if isinstance(expression, tuple):
        return tuple(substitute(item, substitutions) for item in expression)

    while is_variable(expression) and expression in substitutions:
        expression = substitutions[expression]

    return expression


def unify(expression1, expression2, substitutions=None):
    if substitutions is None:
        substitutions = {}

    expression1 = substitute(expression1, substitutions)
    expression2 = substitute(expression2, substitutions)

    if expression1 == expression2:
        return substitutions

    if is_variable(expression1):
        substitutions[expression1] = expression2
        return substitutions

    if is_variable(expression2):
        substitutions[expression2] = expression1
        return substitutions

    if isinstance(expression1, tuple) and isinstance(expression2, tuple):
        if len(expression1) != len(expression2):
            return None

        for item1, item2 in zip(expression1, expression2):
            substitutions = unify(item1, item2, substitutions)

            if substitutions is None:
                return None

        return substitutions

    return None


def forward_chain(initial_facts=None):
    known_facts = list(facts if initial_facts is None else initial_facts)
    explanations = {}

    changed = True

    while changed:
        changed = False

        for rule in rules:
            matches = [{}]

            for condition in rule["body"]:
                new_matches = []

                for substitution in matches:
                    current_condition = substitute(condition, substitution)

                    for fact in known_facts:
                        result = unify(
                            current_condition,
                            fact,
                            substitution.copy()
                        )

                        if result is not None:
                            new_matches.append(result)

                matches = new_matches

            for substitution in matches:
                new_fact = substitute(rule["head"], substitution)

                if new_fact not in known_facts:
                    known_facts.append(new_fact)
                    explanations[new_fact] = rule["head"]
                    changed = True

    return known_facts, explanations


def backward_chain(query, visited=None, known_facts=None):
    if visited is None:
        visited = set()

    if known_facts is None:
        known_facts = facts

    if query in known_facts:
        return True, ["Fact found: " + str(query)]

    if query in visited:
        return False, []

    visited = visited | {query}

    for rule in rules:
        substitutions = unify(rule["head"], query, {})

        if substitutions is None:
            continue

        proof = []
        success = True

        for condition in rule["body"]:
            new_query = substitute(condition, substitutions)

            result, explanation = backward_chain(
                new_query,
                visited,
                known_facts
            )

            if not result:
                success = False
                break

            proof.extend(explanation)

        if success:
            proof.append("Rule used: " + str(rule["head"]))
            return True, proof

    return False, []


if __name__ == "__main__":
    print("Testing Unification:")
    print(
        unify(
            ("has_symptom", "?x", "fever"),
            ("has_symptom", "patient1", "fever")
        )
    )

    print("\nTesting Forward Chaining:")
    all_facts, explanations = forward_chain()
    print("Total facts:", len(all_facts))

    print("\nTesting Backward Chaining:")
    query = ("symptom_group", "patient1", "flu_like")
    result, proof = backward_chain(query)

    print("Query:", query)
    print("Result:", "YES" if result else "NO")

    for step in proof:
        print(step)
