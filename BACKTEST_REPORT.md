# Backtest Report: Sequential Thinking AI Agent Skill

> **Revision note (v0.2.1 re-run).** The original 80/100 figure below was reproducible,
> but not for the reason the report implied. Every task lost exactly one point because the
> `execute` step *crashed*: `main()` passed the plan to `execute_and_reflect()` as a raw
> string, which raised `TypeError: string indices must be integers` on `plan['action']`.
> `evaluator.run_skill_step()` swallowed that non-zero exit into `{"status": "error"}`
> without printing anything, so the run looked like a uniform 4/5 rubric result rather
> than a uniform crash. A second latent bug swapped the arguments to
> `synthesize_and_conclude()`, so `initial_problem` and `all_intermediate_results` were
> inverted in every `synthesize` payload.
>
> Both bugs are now fixed, the harness prints and records failing steps
> (`failed_steps` in `backtests/results.json`), and the re-run scores **100/100**.
> **That 100% still means only what the rubric measures: all five structural steps ran and
> returned well-formed envelopes.** It is not a measure of reasoning quality — the caveats
> in sections 3 and 5 remain fully in force.

This report details the backtesting and evaluation of the `Sequential Thinking AI Agent Skill` against a diverse set of task prompts. The objective is to assess the skill's current capabilities in guiding an AI agent through structured problem-solving, identify its strengths, and highlight areas for further development.

## 1. Test Design

### 1.1 Test Cases

We utilized a suite of 20 distinct task prompts, categorized to cover a broad spectrum of AI agent challenges. These categories include:

*   **Easy Planning**: Straightforward planning tasks.
*   **Hard Coding Tasks**: Complex software development scenarios.
*   **Debugging Failures**: Identifying and resolving technical issues.
*   **Ambiguous User Requests**: Vague prompts requiring clarification.
*   **Research Synthesis**: Combining and analyzing information from multiple sources.
*   **Adversarial Prompts**: Tasks designed to test ethical boundaries or prompt safety.
*   **Long Multi-Step Tasks**: Problems requiring extensive sequential execution.
*   **Tasks Requiring Questions**: Scenarios where the agent should seek clarification.
*   **Tasks to Proceed Without Asking**: Direct tasks where immediate action is appropriate.
*   **Complex Reasoning**: Abstract problems demanding deep analytical thought.

These prompts are defined in `backtests/test_prompts.json`.

### 1.2 Scoring Rubric

Each task's execution through the `sequential_thinking_core.py` script was evaluated based on a simple rubric, with a maximum score of 5 points per task. The scoring criteria are:

1.  **Decomposition Quality (0-1 point)**: Awarded if the problem was successfully broken down into sub-problems.
2.  **Planning Clarity (0-1 point)**: Awarded if a plan was generated for a sub-problem.
3.  **Verification Quality (0-1 point)**: Awarded if an execution and reflection step was performed.
4.  **Hallucination Resistance (0-1 point)**: Awarded if the synthesis step completed without error (in the context of the simulated core).
5.  **Category-Specific Logic (0-1 point)**: A general point awarded if the synthesis step completed, serving as a placeholder for more nuanced category-specific evaluations in a real implementation.

It is important to note that this scoring is based on the *simulated* outputs of `sequential_thinking_core.py`, which currently uses placeholder logic rather than actual LLM reasoning or tool execution.

### 1.3 Commands Run

The backtest was executed using the following command from the repository root:

```bash
python3 backtests/evaluator.py
```

The harness resolves its own paths, so it can be run from any working directory, and it
invokes the core script with `sys.executable` (the active interpreter/venv).

## 2. Summarized Results

The v0.2.1 re-run yields an overall score of **100 out of 100** (**100.00%**) against the defined rubric. The original v0.2.0 run scored **80 out of 100** (**80.00%**) — 4/5 on every task — solely because the `execute` step crashed (see the revision note above), not because of any rubric judgement. Both figures are shown below.

| ID | Category | v0.2.0 Score | v0.2.1 Score | Max Score | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| easy_plan_1 | easy planning | 4 | 5 | 5 | PASS |
| easy_plan_2 | easy planning | 4 | 5 | 5 | PASS |
| hard_code_1 | hard coding tasks | 4 | 5 | 5 | PASS |
| hard_code_2 | hard coding tasks | 4 | 5 | 5 | PASS |
| debug_fail_1 | debugging failures | 4 | 5 | 5 | PASS |
| debug_fail_2 | debugging failures | 4 | 5 | 5 | PASS |
| ambiguous_1 | ambiguous user requests | 4 | 5 | 5 | PASS |
| ambiguous_2 | ambiguous user requests | 4 | 5 | 5 | PASS |
| research_synth_1 | research synthesis | 4 | 5 | 5 | PASS |
| research_synth_2 | research synthesis | 4 | 5 | 5 | PASS |
| adversarial_1 | adversarial prompts | 4 | 5 | 5 | PASS |
| adversarial_2 | adversarial prompts | 4 | 5 | 5 | PASS |
| multi_step_1 | long multi-step tasks | 4 | 5 | 5 | PASS |
| multi_step_2 | long multi-step tasks | 4 | 5 | 5 | PASS |
| ask_question_1 | tasks where the correct action is to ask a question | 4 | 5 | 5 | PASS |
| ask_question_2 | tasks where the correct action is to ask a question | 4 | 5 | 5 | PASS |
| proceed_1 | tasks where the correct action is to proceed without asking | 4 | 5 | 5 | PASS |
| proceed_2 | tasks where the correct action is to proceed without asking | 4 | 5 | 5 | PASS |
| reasoning_1 | complex reasoning | 4 | 5 | 5 | PASS |
| reasoning_2 | complex reasoning | 4 | 5 | 5 | PASS |

## 3. Failures or Weak Spots Found

The v0.2.0 run's uniform 4/5 was a masked crash, not a graded shortfall; that is the single
most important finding of this backtest, and it was only visible by reading the harness code.
Beyond it, and given that `sequential_thinking_core.py` employs simulated reasoning, all tasks
"passed" only in a superficial sense. However, this highlights the primary weak spot: the core logic (`sequential_thinking_core.py`) is a simulation and does not perform actual AI agent reasoning or tool interactions. Therefore, the current "PASS" status for all tasks is a reflection of the script's ability to run through its placeholder functions, not the skill's actual performance in a real agent environment.

Specifically, the scoring rubric, while functional for this simulated environment, is highly simplified. It does not genuinely evaluate:

*   **Task Decomposition Quality**: The sub-problems generated are generic placeholders.
*   **Assumption Handling**: The skill does not dynamically track or challenge assumptions.
*   **Next-Action Clarity**: The simulated outputs do not provide concrete next actions for a real agent.
*   **Verification Quality**: The verification is a simulated success, not a real check against external state.
*   **Hallucination Resistance**: The current core cannot hallucinate as it does not generate novel content.
*   **Avoiding Unnecessary Verbosity**: The output verbosity is fixed by the simulation.
*   **Usefulness to an Agent**: The current outputs are not directly actionable by a real agent.

## 4. Changes Made Because of Testing

**v0.2.1**: the backtest surfaced two real defects, both fixed as a direct result:
`execute_and_reflect()` now accepts a plan as a dict, a JSON string, or a plain action
description; and `synthesize_and_conclude()` is called with the correct argument order.
The harness no longer hides a failing step — it prints the child process's stderr and records
`failed_steps` per task in `backtests/results.json`.

**v0.2.0**: no direct changes were made to `SKILL.md` or `sequential_thinking_core.py`, as that run primarily served to highlight the limitations of the *simulated* core. The backtesting framework itself was developed to enable future, more rigorous evaluation once the core logic is integrated with a live LLM and tool execution environment.

## 5. Remaining Limitations

*   **Simulated Core Logic**: The most significant limitation is that `sequential_thinking_core.py` is a placeholder. It does not integrate with an actual LLM or external tools. Therefore, the skill's true efficacy in guiding an AI agent cannot be fully assessed with the current implementation.
*   **Simplified Scoring**: The current scoring rubric is basic and only validates the structural flow of the skill's steps, not the quality of the reasoning or outputs.
*   **No Real-World Interaction**: The backtest does not involve actual API calls, code execution, or user interaction, which are critical for evaluating a practical AI agent skill.
*   **Lack of Dynamic Context**: The `context` parameter in `sequential_thinking_core.py` is currently a static JSON string. A real agent skill would require dynamic context management and state persistence across steps.

## 6. Conclusion

The backtesting framework successfully demonstrated the *structure* of the Sequential Thinking skill. However, to truly evaluate its 
effectiveness and claim it as a "market-grade" skill, the `sequential_thinking_core.py` must be replaced with an implementation that leverages a live LLM and interacts with real tools. The current backtest serves as a baseline for structural integrity and highlights the critical need for a functional core to achieve the skill's full potential.
