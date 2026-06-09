import json

def understand_problem(problem_statement):
    """Defines the problem statement and its scope."""
    print(f"Understanding problem: {problem_statement}")
    # In a real scenario, this would involve more sophisticated parsing and analysis
    return {"status": "understood", "problem": problem_statement, "scope": "initial"}

def break_down_problem(problem, context):
    """Decomposes the main problem into smaller sub-problems."""
    print(f"Breaking down problem: {problem} with context: {context}")
    # This is a placeholder; real implementation would use LLM to break down
    sub_problems = [
        f"Sub-problem 1 for {problem}",
        f"Sub-problem 2 for {problem}"
    ]
    return {"status": "broken_down", "sub_problems": sub_problems}

def plan_step(sub_problem, context):
    """Outlines specific actions and tools for a sub-problem."""
    print(f"Planning step for: {sub_problem} with context: {context}")
    # Real implementation would involve tool selection and action planning
    plan = {"action": f"Solve {sub_problem}", "tools": ["tool_A", "tool_B"]}
    return {"status": "planned", "plan": plan}

def execute_and_reflect(plan, context):
    """Executes planned actions and evaluates results."""
    print(f"Executing plan: {plan} with context: {context}")
    # Simulate execution and reflection
    result = f"Result of executing {plan['action']}"
    reflection = f"Reflection on {result}: looks good for now."
    return {"status": "executed_and_reflected", "result": result, "reflection": reflection}

def iterate_and_refine(results, context):
    """Adjusts the plan based on reflection and new insights."""
    print(f"Iterating and refining based on results: {results} and context: {context}")
    # This would involve modifying plans or re-running steps
    return {"status": "iterated", "refined_plan": "Adjusted plan based on feedback"}

def synthesize_and_conclude(all_results, initial_problem):
    """Synthesizes findings into a comprehensive solution."""
    print(f"Synthesizing results for: {initial_problem} from {all_results}")
    final_solution = f"Comprehensive solution for {initial_problem} based on all steps."
    return {"status": "completed", "final_solution": final_solution}

def main(problem_statement, current_step, context_json):
    context = json.loads(context_json) if context_json else {}

    if current_step == "understand":
        result = understand_problem(problem_statement)
    elif current_step == "breakdown":
        result = break_down_problem(problem_statement, context)
    elif current_step == "plan":
        result = plan_step(problem_statement, context)
    elif current_step == "execute":
        result = execute_and_reflect(problem_statement, context)
    elif current_step == "reflect":
        result = execute_and_reflect(problem_statement, context) # Reflection is part of execute for simplicity here
    elif current_step == "iterate":
        result = iterate_and_refine(problem_statement, context)
    elif current_step == "synthesize":
        result = synthesize_and_conclude(problem_statement, context)
    else:
        result = {"status": "error", "message": "Invalid step provided."}

    print(json.dumps(result))

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Sequential Thinking AI Agent Skill Core Script')
    parser.add_argument('--problem_statement', type=str, required=True, help='The initial problem or task.')
    parser.add_argument('--current_step', type=str, required=True, help='The current step in the sequential thinking process.')
    parser.add_argument('--context', type=str, default='{}', help='JSON string of relevant context or previous results.')
    args = parser.parse_args()
    main(args.problem_statement, args.current_step, args.context)
