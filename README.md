# Student Academic Guidance: Backward Chaining Expert System

A small rule-based expert system in Python that uses **backward chaining** to decide whether a student is eligible for placement.

## About the Project

This project is for the Logical Reasoning topic "Rule-Based Expert System using Backward Chaining". The program stores some facts about a student and some rules for academic guidance. Then it picks a goal and tries to prove it by working backwards from the goal to the facts. While doing this, it prints every reasoning step.

## Features

- 5 facts about the student
- 5 rules for academic guidance
- Backward chaining using recursion
- Prints the reasoning steps with indentation
- Prints the final conclusion
- Also tests a second goal that fails, to show how failure is handled

## Facts

| Fact | Meaning |
|------|---------|
| `attendance_high` | Student has good attendance (above 75%) |
| `cgpa_good` | Student has a good CGPA |
| `no_backlogs` | Student has no backlogs |
| `projects_done` | Student has completed projects |
| `codes_daily` | Student practises coding daily |

## Rules

| Rule | Condition (IF) | Conclusion (THEN) |
|------|----------------|-------------------|
| 1 | `attendance_high` AND `cgpa_good` | `good_academic_performance` |
| 2 | `no_backlogs` AND `projects_done` | `strong_profile` |
| 3 | `codes_daily` | `good_coding_skills` |
| 4 | `good_academic_performance` AND `strong_profile` AND `good_coding_skills` | `eligible_for_placement` |
| 5 | `low_attendance` | `needs_extra_practice` |

## How to Run

1. Make sure Python 3 is installed.
2. Save the program as `backward_chaining.py`.
3. Open a terminal in that folder and run:

```
python backward_chaining.py
```

No extra libraries are needed.

## How Backward Chaining Works in This Program

Backward chaining is goal-driven. It starts from what we want to prove and goes backwards to the facts.

1. The goal is `eligible_for_placement`.
2. The function `prove()` checks if the goal is already a fact. If yes, it is TRUE.
3. If not, it looks for a rule whose THEN part matches the goal (Rule 4 here).
4. The IF conditions of that rule become new sub-goals, and `prove()` calls itself for each of them.
5. The sub-goals are broken down using Rules 1, 2 and 3 until they reach known facts.
6. If all conditions of a rule are true, the goal is proved. If any condition fails (like `low_attendance`), the rule fails and the goal is not proved.

## Sample Output (short)

```
Goal: eligible_for_placement
Trying to prove: eligible_for_placement
-> Rule found: IF good_academic_performance AND strong_profile AND good_coding_skills THEN eligible_for_placement
   Trying to prove: good_academic_performance
   ...
-> eligible_for_placement is proved by the rule. TRUE
Conclusion: The student is ELIGIBLE FOR PLACEMENT.

Second Goal: needs_extra_practice
-> low_attendance cannot be proved. FALSE
Conclusion: The student does NOT need extra practice.
```

## Changing the Goal or Facts

- To test a different goal, change the `goal` variable in the main program (for example `"good_academic_performance"`).
- To test a different student, add or remove items in the `facts` list. For example, remove `"codes_daily"` and the student will no longer be eligible for placement.

## Concepts Used

- Rule-based expert system
- Backward chaining
- Recursion
- Facts and rules (knowledge base)