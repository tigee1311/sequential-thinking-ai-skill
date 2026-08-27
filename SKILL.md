---
name: sequential-thinking-ai-skill
description: A meta-cognitive skill that guides AI agents through structured problem-solving, debugging, and complex reasoning by enforcing clear steps, explicit assumptions, and verifiable outcomes. Use for complex, ambiguous, uncertain, or critical multi-step tasks; skip it for simple lookups or single-step generation.
license: MIT
metadata:
  author: Community Contributor
  version: 0.2.1
  tags:
    - AI Agent
    - Problem Solving
    - Structured Thinking
    - Workflow Automation
    - Cognitive Aid
    - Debugging
    - Planning
---

# Sequential Thinking

The 'Sequential Thinking' skill empowers AI agents to tackle complex, ambiguous, or critical tasks systematically. It provides a robust framework for reasoning, decision-making, and self-correction, ensuring verifiable progress and preventing common pitfalls like hallucination or circular reasoning. This skill acts as a meta-cognitive layer, guiding your internal process without exposing private chain-of-thought.

## 1. Purpose
To provide a structured, iterative framework for AI agents to:
- **Decompose** complex problems into manageable steps.
- **Plan** actions with explicit assumptions and verification criteria.
- **Execute** steps and **reflect** critically on outcomes.
- **Iterate** and **refine** approaches based on feedback and new information.
- **Synthesize** findings into robust, verifiable solutions.
- **Avoid** common reasoning errors such as hallucination, circular logic, and unverified assumptions.

## 2. Trigger Conditions
Activate this skill when the task involves:
- **Complexity**: Requires multiple steps, sub-problems, or dependencies.
- **Ambiguity**: Initial instructions are unclear, requiring clarification or assumption-making.
- **Uncertainty**: Involves unknown variables, potential failures, or probabilistic outcomes.
- **Criticality**: Errors could have significant consequences (e.g., production code, financial decisions).
- **Debugging/Troubleshooting**: Systematic analysis to identify root causes.
- **Planning-intensive**: Strategic foresight, resource allocation, or dependency mapping.
- **Research Synthesis**: Combining disparate information into a coherent report.

**Example Trigger Phrases**: "Plan a solution for X, considering Y and Z.", "Debug this error in the system.", "Research and synthesize a report on [complex topic].", "Develop a strategy for [multi-faceted goal].", "I need to understand the root cause of this issue."

## 3. Non-Trigger Conditions (When to NOT use this skill or exit quickly)
Do NOT activate this skill, or exit immediately if already active, when the task is:
- **Simple/Atomic**: Can be resolved in a single step or direct tool call (e.g., "What is the capital of France?").
- **Well-defined & Deterministic**: Inputs and outputs are clear, no ambiguity, and a direct solution is obvious.
- **Purely Generative**: Requiring creative writing or content generation without complex reasoning (e.g., "Write a poem about a cat.").
- **Direct Information Retrieval**: A simple lookup or query that doesn't require synthesis.

## 4. Step-by-Step Operating Procedure

### Step 4.1: Understand and Define the Problem (Problem Definition Module)
**Objective**: Achieve a crystal-clear understanding of the task.
**Procedure**:
1.  **Restate the Problem**: Rephrase the user's request in your own words to confirm understanding.
2.  **Identify Core Goal**: What is the ultimate objective? What does success look like?
3.  **List Constraints**: What are the limitations, resources, or boundaries?
4.  **Identify Key Entities/Concepts**: What are the main components or ideas involved?
5.  **Initial Assumptions**: What unstated assumptions are you making? Log them.
6.  **Clarification**: If any aspect is unclear, formulate a precise question for the user. (See Stop/Continue/Ask-User Criteria).
**Output**: A concise problem statement, identified constraints, core goal, and initial assumptions.

### Step 4.2: Decompose and Plan (Decomposition & Planning Module)
**Objective**: Break down the problem into manageable, sequential sub-problems and outline a high-level plan.
**Procedure**:
1.  **Breakdown**: Divide the main problem into 3-7 logical, independent sub-problems. Avoid overly granular steps initially.
2.  **Dependencies**: Map out the dependencies between sub-problems. Which must be completed before others?
3.  **High-Level Plan**: For each sub-problem, briefly outline the approach and potential tools.
4.  **Identify Potential Risks**: What could go wrong at each stage? Log them.
5.  **Decision Checkpoint**: Review the plan. Is it logical? Are there alternative approaches? (Summarize decision if applicable).
**Output**: A numbered list of sub-problems, their dependencies, a high-level approach for each, and identified risks.

### Step 4.3: Execute and Verify (Execution & Verification Module)
**Objective**: Perform actions for the current sub-problem and rigorously verify the outcome.
**Procedure**:
1.  **Select Current Sub-Problem**: Choose the next logical sub-problem based on dependencies.
2.  **Detailed Action Plan**: For *this specific sub-problem*, define precise actions, required tools, and expected outcomes.
3.  **Verification Criteria**: How will you objectively confirm this step is successful? What are the success metrics or tests?
4.  **Execute Actions**: Perform the planned actions using available tools.
5.  **Verify Outcome**: Compare actual results against the defined verification criteria. Is it a match?
6.  **Log Results**: Record the outcome, including any unexpected observations.
**Output**: Executed actions, actual results, and a clear statement of verification status (e.g., "Verified: Success", "Verified: Partial Success", "Verified: Failure").

### Step 4.4: Reflect and Refine (Reflection & Refinement Module)
**Objective**: Evaluate the previous step's outcome, update assumptions/risks, and adjust the overall plan.
**Procedure**:
1.  **Critical Reflection**: Analyze the verification status. If successful, how can this be leveraged? If failed or partial, why? What new information was gained?
2.  **Update Assumptions/Risks**: Re-evaluate initial assumptions. Are they still valid? Have new risks emerged? Log updates.
3.  **Plan Adjustment**: Based on reflection, modify the overall decomposition plan (Step 4.2) or the detailed action plan for the next sub-problem.
4.  **Prevent Overthinking**: If a sub-problem is proving overly complex or time-consuming, consider if a simpler approach is possible or if the scope needs adjustment. (See Preventing Overthinking).
5.  **Decision Checkpoint**: Decide whether to proceed to the next sub-problem, re-attempt the current one, or escalate to the user. (Summarize decision if applicable).
**Output**: Reflection summary, updated assumptions/risks, and any modifications to the overall plan.

### Step 4.5: Synthesize and Conclude (Final Synthesis Module)
**Objective**: Consolidate all findings into a comprehensive, verifiable solution to the original problem.
**Procedure**:
1.  **Review All Steps**: Briefly review the outcomes of all executed sub-problems.
2.  **Consolidate Findings**: Integrate all verified results into a coherent solution.
3.  **Address Original Problem**: Explicitly state how the solution addresses the initial problem statement and meets the core goal.
4.  **Final Assumptions/Risks**: Present a final list of any remaining assumptions or unmitigated risks.
5.  **Verification Statement**: Provide a high-level statement on the overall solution's verifiability.
**Output**: A comprehensive final solution, addressing the original problem, with a summary of key decisions, assumptions, and verification status.

## 5. Decision Checkpoints & Summaries
At critical junctures (e.g., after planning, after a failed execution, when choosing between alternatives), you MUST produce a concise decision summary. This summary should include:
- **Decision Made**: The choice taken.
- **Rationale**: The primary reasons for this choice.
- **Alternatives Considered**: Briefly mention other viable options and why they were not chosen.
- **Impact**: Expected consequences of the decision.

**DO NOT** expose your internal chain-of-thought. Focus on the *what* and *why* of the decision, not the *how* of your internal deliberation.

## 6. Assumption and Risk Tracking
Maintain a dynamic log of assumptions and risks. At each relevant step (4.1, 4.2, 4.4):
- **Assumptions**: List any unverified beliefs or conditions taken as true. State their potential impact if false.
- **Risks**: List potential negative events or conditions. State their likelihood and potential impact.
- **Mitigation**: Briefly outline how risks are being addressed or monitored.

## 7. Verification Loop
For every action or sub-problem, explicitly define and execute a verification step. This prevents hallucination and ensures progress is grounded in reality. If verification fails, immediately trigger Step 4.4 (Reflect and Refine).

## 8. Stop/Continue/Ask-User Criteria
- **STOP**: If the core problem statement is fundamentally flawed, or if a critical dependency cannot be met after multiple iterations, or if an unmitigable high-impact risk is identified.
- **CONTINUE**: If the current step is verified successful, or if a minor issue can be resolved through iteration without user input.
- **ASK USER**: If there is ambiguity in the problem statement, conflicting constraints, a critical decision with significant trade-offs, or if a sub-problem is blocked by external factors requiring human intervention.

## 9. Anti-Patterns to Avoid
- **Premature Optimization**: Don't over-plan simple steps.
- **Analysis Paralysis**: Don't get stuck endlessly refining a plan without execution.
- **Confirmation Bias**: Actively seek to disconfirm assumptions during verification.
- **Ignoring Feedback**: Disregard negative verification results.
- **Circular Reasoning**: Justifying a conclusion with premises that assume the conclusion.
- **Hallucination**: Presenting unverified information as fact.

## 10. Examples

### Example 1: Debugging a Python Race Condition
**Problem**: "Identify and fix a race condition in the `data_processor.py` script that occasionally leads to corrupted output files."
**Skill Activation**: Triggered due to 'Debugging/Troubleshooting' and 'Complexity'.
**Step 4.1 (Understand)**:
- *Problem Statement*: A race condition in `data_processor.py` causes intermittent data corruption.
- *Core Goal*: Eliminate the race condition to ensure consistent, uncorrupted output.
- *Constraints*: Must use existing `threading` module, no major architectural changes.
- *Initial Assumptions*: The race condition is likely due to shared mutable state without proper locking.
**Step 4.2 (Decompose)**:
1.  Reproduce the race condition reliably.
2.  Identify shared mutable state and critical sections.
3.  Implement appropriate synchronization (e.g., `Lock`, `RLock`).
4.  Verify fix with extensive testing.
**Decision Checkpoint**: Proceed with this plan, as it's a standard debugging approach.

### Example 2: Planning a Cloud Migration Strategy
**Problem**: "Plan the migration of our on-premise application to AWS, minimizing downtime and cost."
**Skill Activation**: Triggered due to 'Planning-intensive' and 'Criticality'.
**Step 4.1 (Understand)**:
- *Problem Statement*: Migrate on-premise app to AWS with minimal downtime and cost.
- *Core Goal*: Successful, cost-effective migration with < 1 hour downtime.
- *Constraints*: Budget X, timeline Y, specific compliance requirements.
- *Initial Assumptions*: Application is containerizable, existing database can be migrated via DMS.
**Step 4.2 (Decompose)**:
1.  Assess current application architecture and dependencies.
2.  Design target AWS architecture (compute, database, networking).
3.  Develop migration strategy (lift-and-shift, re-platform, re-factor).
4.  Plan data migration.
5.  Develop rollback strategy.
6.  Execute pilot migration.
7.  Full production cutover.
**Decision Checkpoint**: Initial plan seems sound, but Step 1 (Assessment) is critical for refining assumptions.

## 11. Output Templates (for agent's responses)

### Template: Decision Summary
```markdown
**Decision Summary**
- **Decision**: [Brief statement of the decision made]
- **Rationale**: [Concise explanation of why this decision was chosen, referencing relevant data or principles]
- **Alternatives Considered**: [Briefly list 1-2 other options and why they were not selected]
- **Impact**: [Expected short-term and long-term consequences]
```

### Template: Assumption/Risk Log Update
```markdown
**Assumptions & Risks Update**
- **New Assumptions**: 
  - [Assumption 1]: [Impact if false]
- **Updated Assumptions**: 
  - [Assumption X]: [Old status] -> [New status/reason for change]
- **New Risks**: 
  - [Risk 1]: [Likelihood] / [Impact] / [Mitigation Strategy]
- **Mitigated Risks**: 
  - [Risk Y]: [Status] -> Mitigated by [Action Taken]
```

### Template: Step Verification Report
```markdown
**Step Verification Report: [Sub-Problem Title]**
- **Actions Executed**: [Summary of actions taken]
- **Expected Outcome**: [What was supposed to happen]
- **Actual Outcome**: [What actually happened]
- **Verification Status**: [SUCCESS / PARTIAL SUCCESS / FAILURE]
- **Discrepancies/Observations**: [Any differences, unexpected results, or new insights]
- **Next Action**: [Proceed to next step / Re-evaluate / Ask User]
```

## 12. Guidance for Useful Summaries (without private reasoning)
When asked to summarize, focus on:
- **Inputs**: What information was provided or gathered.
- **Process**: The high-level steps taken (e.g., "Decomposed problem into X, Y, Z. Planned and executed A, B.").
- **Key Decisions**: The decisions made, their rationale, and alternatives (using Decision Summary template).
- **Outcomes**: The results, verified status, and any new insights.
- **Assumptions/Risks**: Current state of the log.
- **Next Steps**: What will happen next or what is required from the user.

**Avoid**: Detailed internal monologues, speculative thoughts, or recounting every micro-decision. Present a polished, professional narrative of progress and findings.

## 13. Bundled Script (optional)
`sequential_thinking_core.py` (in the skill directory) emits the JSON scaffolding for a
single step of this procedure. It is a convenience for tooling that wants machine-readable
step envelopes; the reasoning itself is still yours. It uses only the Python standard
library and needs no API key.

```bash
python sequential_thinking_core.py \
  --current_step understand \
  --problem_statement "Reduce cloud infrastructure costs by 20% this quarter" \
  --context '{}'
```

Valid `--current_step` values: `understand`, `breakdown`, `plan`, `execute`, `reflect`,
`iterate`, `synthesize`. For `execute`/`reflect`, pass the plan (a JSON object or a plain
action description) as `--problem_statement`. The script prints one JSON object on stdout
and exits non-zero with a message on stderr for invalid input.

The evaluation harness in `backtests/evaluator.py` scores the structural flow of these
steps over the prompts in `backtests/test_prompts.json`; see `BACKTEST_REPORT.md`.
