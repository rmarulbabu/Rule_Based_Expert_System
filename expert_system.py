# Student Academic Guidance using Backward Chaining

# Facts about the student
facts = ["attendance_high", "cgpa_good", "no_backlogs", "projects_done", "codes_daily"]

# Rules: (list of conditions, conclusion)
rules = [
    (["attendance_high", "cgpa_good"], "good_academic_performance"),
    (["no_backlogs", "projects_done"], "strong_profile"),
    (["codes_daily"], "good_coding_skills"),
    (["good_academic_performance", "strong_profile", "good_coding_skills"], "eligible_for_placement"),
    (["low_attendance"], "needs_extra_practice"),
]


# Backward chaining function
def prove(goal, level=0, visiting=()):
    if goal in visiting:
        print("   " * level + "-> " + goal + " is part of a rule cycle. FALSE")
        return False
    space = "   " * level          # for indentation
    print(space + "Trying to prove:", goal)

    # Step 1: check if goal is already a fact
    if goal in facts:
        print(space + "-> " + goal + " is a fact. TRUE")
        return True

    # Step 2: find rules whose conclusion is our goal
    for conditions, result in rules:
        if result == goal:
            print(space + "-> Rule found: IF " + " AND ".join(conditions) + " THEN " + result)

            # Step 3: prove every condition of the rule
            all_true = True
            for c in conditions:
                if not prove(c, level + 1, visiting + (goal,)):
                    all_true = False
                    break

            if all_true:
                print(space + "-> " + goal + " is proved by the rule. TRUE")
                return True

    # Step 4: no fact and no rule worked
    print(space + "-> " + goal + " cannot be proved. FALSE")
    return False


def main():
    print("Facts:", facts)
    print("\nRules:")
    for i, (cond, res) in enumerate(rules, 1):
        print("Rule " + str(i) + ": IF " + " AND ".join(cond) + " THEN " + res)

    goal = "eligible_for_placement"
    print("\nGoal:", goal)
    print("-" * 50)

    result = prove(goal)

    print("-" * 50)
    if result:
        print("Conclusion: The student is ELIGIBLE FOR PLACEMENT.")
    else:
        print("Conclusion: The student is NOT eligible for placement.")

    # Testing another goal which will fail
    print("\n\nSecond Goal: needs_extra_practice")
    print("-" * 50)
    result2 = prove("needs_extra_practice")
    print("-" * 50)
    if result2:
        print("Conclusion: The student NEEDS extra practice.")
    else:
        print("Conclusion: The student does NOT need extra practice.")

if __name__ == "__main__":
    main()
