"""Core helper script for the Sequential Thinking agent skill.

The functions below do not perform real LLM inference: they produce the
structured *scaffolding* (scope, sub-problems, plans, reflections) that the
calling agent fills in with its own reasoning.  ``_simulate_llm_reasoning`` is
an explicit placeholder for that agent-side reasoning, so the script stays
runnable offline and needs no API key or third-party package.
"""

import argparse
import json
import sys
import time

STEPS = (
    "understand",
    "breakdown",
    "plan",
    "execute",
    "reflect",
    "iterate",
    "synthesize",
)


def _simulate_llm_reasoning(prompt):
    """Simulates a more complex LLM reasoning process."""
    time.sleep(0.1) # Simulate processing time
    return f"Advanced reasoning output for: {prompt}"

def understand_problem(problem_statement):
    """Defines the problem statement and its scope with enhanced understanding."""
    reasoning = _simulate_llm_reasoning(f"Analyze problem statement: {problem_statement}")
    scope_analysis = f"Initial scope derived from: {problem_statement}. Focus on key entities and constraints."
    return {
        "status": "understood",
        "problem": problem_statement,
        "scope": scope_analysis,
        "initial_analysis": reasoning
    }

def break_down_problem(problem, context):
    """Decomposes the main problem into smaller, logically ordered sub-problems using advanced reasoning."""
    reasoning = _simulate_llm_reasoning(f"Break down problem: {problem} given context: {context}")
    sub_problems = [
        f"Sub-problem A: {problem} - component 1 (based on {reasoning})",
        f"Sub-problem B: {problem} - component 2 (based on {reasoning})",
        f"Sub-problem C: {problem} - component 3 (based on {reasoning})"
    ]
    return {
        "status": "broken_down",
        "original_problem": problem,
        "sub_problems": sub_problems,
        "breakdown_reasoning": reasoning
    }

def plan_step(sub_problem, context):
    """Outlines specific actions and tools required for a sub-problem, considering context and potential challenges."""
    reasoning = _simulate_llm_reasoning(f"Plan for sub-problem: {sub_problem} with context: {context}")
    plan = {
        "action": f"Execute solution for {sub_problem}",
        "tools_required": ["data_analysis_tool", "api_integration_tool"],
        "estimated_complexity": "medium",
        "planning_details": reasoning
    }
    return {
        "status": "planned",
        "sub_problem": sub_problem,
        "plan": plan
    }

def _coerce_plan(plan):
    """Normalises a plan into a dict with an ``action`` key.

    The CLI can only hand us a string, so a plan arriving from ``--problem_statement``
    is either a JSON object or a bare description of the action to perform.
    """
    if isinstance(plan, str):
        try:
            decoded = json.loads(plan)
        except ValueError:
            decoded = None
        plan = decoded if isinstance(decoded, dict) else {"action": plan}
    if not isinstance(plan, dict):
        raise TypeError(f"plan must be a mapping or a string, got {type(plan).__name__}")
    if "action" not in plan:
        plan = {**plan, "action": "Execute the planned step"}
    return plan


def execute_and_reflect(plan, context):
    """Executes planned actions, simulates results, and critically evaluates outcomes for reflection."""
    plan = _coerce_plan(plan)
    execution_log = f"Simulating execution of: {plan['action']}."
    simulated_result = f"Simulated outcome for {plan['action']}: Data processed, API call successful."
    reflection_reasoning = _simulate_llm_reasoning(f"Reflect on execution of {plan['action']} with result: {simulated_result}")
    reflection = f"Critical reflection: {reflection_reasoning}. Initial assessment indicates success, but further iteration may be beneficial."
    return {
        "status": "executed_and_reflected",
        "plan_executed": plan,
        "execution_log": execution_log,
        "result": simulated_result,
        "reflection": reflection
    }

def iterate_and_refine(results, context):
    """Adjusts the plan based on reflection, new insights, and determines if further iteration is needed."""
    iteration_reasoning = _simulate_llm_reasoning(f"Iterate and refine based on results: {results} and context: {context}")
    
    # Simulate a decision point for iteration
    should_continue_iterating = len(context.get("iterations", [])) < 2 # Simple condition for demo
    
    if should_continue_iterating:
        refined_plan = f"Adjusted plan based on feedback and {iteration_reasoning}. Next step: re-evaluate sub-problem B."
        status = "iterated_and_refining"
    else:
        refined_plan = f"No further iteration deemed necessary. Final refinements based on {iteration_reasoning}."
        status = "iteration_complete"
        
    return {
        "status": status,
        "previous_results": results,
        "refined_plan": refined_plan,
        "iteration_reasoning": iteration_reasoning,
        "continue_iterating": should_continue_iterating
    }

def synthesize_and_conclude(all_results, initial_problem):
    """Synthesizes findings from all steps into a comprehensive, robust solution."""
    synthesis_reasoning = _simulate_llm_reasoning(f"Synthesize all results for: {initial_problem} from {all_results}")
    final_solution = f"Comprehensive and robust solution for {initial_problem} based on all sequential steps and deep synthesis: {synthesis_reasoning}."
    return {
        "status": "completed",
        "initial_problem": initial_problem,
        "all_intermediate_results": all_results,
        "final_solution": final_solution,
        "synthesis_reasoning": synthesis_reasoning
    }

def main(problem_statement, current_step, context_json):
    """Dispatches a single step and prints its JSON result. Returns an exit code."""
    try:
        context = json.loads(context_json) if context_json else {}
    except ValueError as exc:
        print(f"error: --context must be a JSON object: {exc}", file=sys.stderr)
        return 2

    if current_step == "understand":
        result = understand_problem(problem_statement)
    elif current_step == "breakdown":
        result = break_down_problem(problem_statement, context)
    elif current_step == "plan":
        result = plan_step(problem_statement, context)
    elif current_step in ("execute", "reflect"):
        # Reflection is integrated into execute_and_reflect for a more natural flow.
        result = execute_and_reflect(problem_statement, context)
    elif current_step == "iterate":
        result = iterate_and_refine(problem_statement, context)
    elif current_step == "synthesize":
        result = synthesize_and_conclude(all_results=context, initial_problem=problem_statement)
    else:
        print(
            f"error: unknown step {current_step!r}; expected one of {', '.join(STEPS)}",
            file=sys.stderr,
        )
        return 2

    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Sequential Thinking AI Agent Skill Core Script')
    parser.add_argument('--problem_statement', type=str, required=True,
                        help='The initial problem or task. For the "execute"/"reflect" steps this '
                             'is the plan (JSON object or action description) to act on.')
    parser.add_argument('--current_step', type=str, required=True, choices=STEPS,
                        help='The current step in the sequential thinking process.')
    parser.add_argument('--context', type=str, default='{}',
                        help='JSON object of relevant context or previous results.')
    args = parser.parse_args()
    sys.exit(main(args.problem_statement, args.current_step, args.context))
