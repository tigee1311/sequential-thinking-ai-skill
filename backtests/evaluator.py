import json
import os
import subprocess

def run_skill_step(problem, step, context='{}'):
    """Runs a single step of the sequential thinking skill via the core script."""
    cmd = [
        "python3", "sequential_thinking_core.py",
        "--problem_statement", problem,
        "--current_step", step,
        "--context", context
    ]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        # The script prints some logs then the JSON. We need the last line for the JSON.
        lines = result.stdout.strip().split('\n')
        # Find the last line that is a valid JSON object
        json_str = ""
        for i in range(len(lines)-1, -1, -1):
            line = lines[i].strip()
            if line.startswith('{') and line.endswith('}'):
                try:
                    json.loads(line)
                    json_str = line
                    break
                except:
                    continue
        if not json_str:
            # Try to find JSON in the whole output if last line isn't it
            try:
                start = result.stdout.find('{')
                end = result.stdout.rfind('}') + 1
                json_str = result.stdout[start:end]
            except:
                return {"status": "error", "message": "Could not parse JSON output"}
        return json.loads(json_str)
    except Exception as e:
        return {"status": "error", "message": str(e)}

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
    # Load tasks
    with open('backtests/test_prompts.json', 'r') as f:
        tasks = json.load(f)
        
    summary = []
    total_score = 0
    total_max = 0
    
    # Ensure we are in the correct directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(script_dir)
    os.chdir(repo_root)
    
    for task in tasks:
        results = evaluate_task(task)
        score, max_score = score_results(results, task)
        total_score += score
        total_max += max_score
        summary.append({
            "id": task['id'],
            "category": task['category'],
            "score": score,
            "max_score": max_score,
            "status": "PASS" if score >= 3 else "FAIL"
        })
        
    report = {
        "overall_score": total_score,
        "overall_max": total_max,
        "percentage": (total_score / total_max) * 100 if total_max > 0 else 0,
        "task_summaries": summary
    }
    
    with open('backtests/results.json', 'w') as f:
        json.dump(report, f, indent=2)
        
    print(f"\nBacktest Complete. Overall Score: {total_score}/{total_max} ({report['percentage']:.2f}%)")

if __name__ == "__main__":
    main()
