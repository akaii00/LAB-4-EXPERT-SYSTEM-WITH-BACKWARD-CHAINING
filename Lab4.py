rules = {
    "cheetah": [["has_fur", "eats_meat", "has_tawny_color", "has_dark_spots"]],
    "tiger": [["has_fur", "eats_meat", "has_tawny_color", "has_stripes"]],
    "lion": [["has_fur", "eats_meat", "has_tawny_color", "has_mane"]],
}

facts = {"has_fur", "eats_meat", "has_tawny_color", "has_dark_spots"}

def infer_backward(goal, facts, rules, depth=0):
    indent = "  " * depth
    print(f"{indent}Trying to prove: {goal}")

    if goal in facts:
        print(f"{indent}✔ {goal} is already known (fact).")
        return True

    if goal in rules:
        for conditions in rules[goal]:
            print(f"{indent}Checking rule: IF {conditions} THEN {goal}")
            all_proven = True
            for condition in conditions:
                if not infer_backward(condition, facts, rules, depth + 1):
                    all_proven = False
                    break
            if all_proven:
                print(f"{indent}✔ Goal {goal} has been proven by rules.")
                return True

    print(f"{indent}✘ Failed to prove: {goal}")
    return False

if __name__ == "__main__":
    print("Backward Chaining Expert System\n")

    print("\n Test 1: Goal = cheetah ")
    result_cheetah = infer_backward("cheetah", facts, rules)
    print(f"\nConclusion: Cheetah proven? {result_cheetah}")

    print("\n Test 2: Goal = tiger ")
    result_tiger = infer_backward("tiger", facts, rules)
    print(f"\nConclusion: Tiger proven? {result_tiger}")

    print("\nAdding fact: has_stripes")
    facts.add("has_stripes")
    result_tiger2 = infer_backward("tiger", facts, rules)
    print(f"\nConclusion: Tiger proven with stripes fact? {result_tiger2}")
