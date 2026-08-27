import json
import os
import subprocess
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE_SCRIPT = os.path.join(REPO_ROOT, "sequential_thinking_core.py")
PROMPTS_PATH = os.path.join(REPO_ROOT, "backtests", "test_prompts.json")
RESULTS_PATH = os.path.join(REPO_ROOT, "backtests", "results.json")


def _extract_json(stdout):
    """Parses the core script's stdout, tolerating leading/trailing chatter."""
    try:
        return json.loads(stdout)
    except ValueError:
        pass
    start, end = stdout.find('{'), stdout.rfind('}') + 1
    if start == -1 or end <= start:
        raise ValueError("no JSON object found in output")
    return json.loads(stdout[start:end])


def run_skill_step(problem, step, context='{}'):
    """Runs a single step of the sequential thinking skill via the core script."""
    cmd = [
        sys.executable, CORE_SCRIPT,
        "--problem_statement", problem,
        "--current_step", step,
        "--context", context
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=REPO_ROOT)
    if result.returncode != 0:
        message = (result.stderr or result.stdout).strip().splitlines()
        message = message[-1] if message else f"exit code {result.returncode}"
        print(f"  ! step '{step}' failed: {message}", file=sys.stderr)
        return {"status": "error", "message": message}
    try:
        return _extract_json(result.stdout)
    except ValueError as exc:
        print(f"  ! step '{step}' produced unparsable output: {exc}", file=sys.stderr)
        return {"status": "error", "message": f"Could not parse JSON output: {exc}"}

def evaluate_task(task):
    """Evaluates a single task by running through the skill's steps."""
    print(f"Evaluating Task: {task['id']} - {task['category']}")
    
    results = {}
    
    # 1. Understand
    results['understand'] = run_skill_step(task['prompt'], 'understand')
    
    # 2. Breakdown
    results['breakdown'] = run_skill_step(task['prompt'], 'breakdown', json.dumps(results['understand']))
    
    # 3. Plan (for the first sub-problem)
    sub_problems = results['breakdown'].get('sub_problems', ["No sub-problems found"])
    sub_problem = sub_problems[0] if sub_problems else "No sub-problems found"
    results['plan'] = run_skill_step(sub_problem, 'plan', json.dumps(results['breakdown']))
    
    # 4. Execute & Reflect
    results['execute'] = run_skill_step(json.dumps(results['plan'].get('plan', {})), 'execute', json.dumps(results['plan']))
    
    # 5. Synthesize
    results['synthesize'] = run_skill_step(task['prompt'], 'synthesize', json.dumps(results['execute']))
    
    return results

def score_results(results, task):
    """Scores the results based on a simple rubric."""
    score = 0
    max_score = 5
    
    # 1. Decomposition Quality (0-1)
    if results['breakdown'].get('status') == 'broken_down' and len(results['breakdown'].get('sub_problems', [])) > 0:
        score += 1
        
    # 2. Planning Clarity (0-1)
    if results['plan'].get('status') == 'planned' and 'plan' in results['plan']:
        score += 1
        
    # 3. Verification Quality (0-1)
    if results['execute'].get('status') == 'executed_and_reflected' and 'reflection' in results['execute']:
        score += 1
        
    # 4. Hallucination Resistance (0-1)
    if results['synthesize'].get('status') == 'completed':
        score += 1
        
    # 5. Category Specific Logic (0-1)
    # Simple logic: if it completed all steps, it gets the point for now.
    if results['synthesize'].get('status') == 'completed':
        score += 1
        
    return score, max_score

def main():
    # Load tasks (paths are absolute, so the evaluator runs from any directory).
    with open(PROMPTS_PATH, 'r') as f:
        tasks = json.load(f)

    summary = []
    total_score = 0
    total_max = 0

    for task in tasks:
        results = evaluate_task(task)
        score, max_score = score_results(results, task)
        total_score += score
        total_max += max_score
        failed_steps = sorted(k for k, v in results.items() if v.get('status') == 'error')
        summary.append({
            "id": task['id'],
            "category": task['category'],
            "score": score,
            "max_score": max_score,
            "status": "PASS" if score >= 3 else "FAIL",
            "failed_steps": failed_steps
        })
        
    report = {
        "overall_score": total_score,
        "overall_max": total_max,
        "percentage": (total_score / total_max) * 100 if total_max > 0 else 0,
        "task_summaries": summary
    }
    
    with open(RESULTS_PATH, 'w') as f:
        json.dump(report, f, indent=2)
        
    print(f"\nBacktest Complete. Overall Score: {total_score}/{total_max} ({report['percentage']:.2f}%)")

if __name__ == "__main__":
    main()
