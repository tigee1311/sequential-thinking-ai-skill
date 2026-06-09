# Design Document: Sequential Thinking AI Agent Skill (Redesigned)

This document outlines the architectural redesign for the `Sequential Thinking AI Agent Skill`, transforming it into a robust, market-grade tool for guiding AI agents through complex problem-solving, debugging, and reasoning processes. The design prioritizes practical utility, hallucination resistance, and transparent decision-making without exposing internal chain-of-thought.

## 1. Core Principles

*   **Guidance, Not Simulation**: The skill's primary role is to provide a structured framework for the agent's own reasoning, not to simulate reasoning itself. It acts as a meta-cognitive layer.
*   **Transparency & Verifiability**: All outputs must be verifiable and grounded in observable actions or explicit assumptions.
*   **Efficiency**: Prevent unnecessary computation or overthinking by defining clear trigger and non-trigger conditions, and explicit stop criteria.
*   **Robustness**: Design for uncertainty, potential failures, and the need for iterative refinement.
*   **Community-Focused**: Ensure the skill is easy to understand, integrate, and extend by other developers.

## 2. Skill Trigger Conditions

The skill should trigger when the agent encounters tasks that are:

*   **Complex**: Requiring multiple steps, sub-problems, or dependencies.
*   **Ambiguous**: Lacking clear initial instructions, requiring clarification or assumption-making.
*   **Uncertain**: Involving unknown variables, potential failures, or probabilistic outcomes.
*   **Critical**: Where errors could have significant consequences (e.g., production code changes, financial decisions).
*   **Debugging/Troubleshooting**: Requiring systematic analysis to identify root causes.
*   **Planning-intensive**: Involving strategic foresight, resource allocation, or dependency mapping.

**Example Trigger Phrases**: 

*   "Plan a solution for X, considering Y and Z."
*   "Debug this error in the system."
*   "Research and synthesize a report on [complex topic]."
*   "Develop a strategy for [multi-faceted goal]."
*   "I need to understand the root cause of this issue."

## 3. Non-Trigger Conditions

The skill should **not** trigger, or should quickly exit, when the task is:

*   **Simple/Atomic**: Can be resolved in a single step or direct tool call.
*   **Well-defined & Deterministic**: Inputs and outputs are clear, no ambiguity.
*   **Purely Generative**: Requiring creative writing or content generation without complex reasoning.
*   **Direct Information Retrieval**: A simple lookup or query.

**Example Non-Trigger Phrases**:

*   "What is the capital of France?"
*   "Write a poem about a cat."
*   "Summarize this article (if the article is short and straightforward)."
*   "Generate an image of a dog."

## 4. Outputs Produced by the Skill

The skill should guide the agent to produce the following structured outputs at various stages:

*   **Problem Statement Refinement**: A clear, concise re-statement of the problem, including identified constraints and objectives.
*   **Decomposition Plan**: A list of sequential sub-problems or steps, with dependencies.
*   **Action Plan for Current Step**: Specific actions, tools, and expected outcomes for the immediate task.
*   **Assumptions & Risks Log**: A dynamic list of assumptions made and potential risks, updated iteratively.
*   **Verification Criteria**: How the agent will confirm the success of the current step.
*   **Reflection Summary**: A concise evaluation of the previous step's outcome, comparing it to expectations.
*   **Decision Summary**: When a choice is made (e.g., alternative paths, tool selection), a summary of the decision, rationale, and alternatives considered.
*   **Final Solution Summary**: A comprehensive overview of the solution, its components, and how it addresses the original problem.

## 5. Handling Uncertainty

Uncertainty is inherent in complex tasks. The skill will guide the agent to:

*   **Identify Unknowns**: Explicitly list what is not known or what data is missing.
*   **Formulate Assumptions**: Make necessary assumptions, clearly stating them and their potential impact.
*   **Prioritize Information Gathering**: If unknowns are critical, prioritize steps to gather more information.
*   **Contingency Planning**: Develop alternative paths or fallback strategies for high-risk assumptions or potential failures.
*   **Probabilistic Reasoning**: Where applicable, consider the likelihood of different outcomes.

## 6. Preventing Overthinking

To avoid unnecessary computation and circular reasoning, the skill will incorporate:

*   **Clear Exit Conditions**: Define when a sub-problem is sufficiently solved or when the overall task is complete.
*   **Time/Resource Budgeting**: Encourage the agent to estimate effort and avoid excessive iteration on minor details.
*   **Heuristics**: Provide general rules of thumb for decision-making when perfect information is unavailable.
*   **Meta-Reflection**: Periodically prompt the agent to ask, "Is this the most efficient path? Am I making progress?"

## 7. Verifying Progress

Each step will include explicit verification mechanisms:

*   **Expected Outcomes**: Define what success looks like for the current step *before* execution.
*   **Self-Correction Loops**: If actual outcomes deviate from expected, trigger a re-evaluation and refinement phase.
*   **Cross-Referencing**: Compare results against multiple sources or methods where possible.
*   **Checklists**: For critical tasks, use predefined checklists to ensure all necessary conditions are met.

## 8. Avoiding Exposing Hidden Chain-of-Thought

The skill will guide the agent to produce concise, actionable summaries for external consumption, without revealing the full internal reasoning process:

*   **Focus on Outcomes**: Summaries should highlight decisions, actions taken, results, and next steps.
*   **Structured Reporting**: Use templates for reporting assumptions, risks, and verification status.
*   **Abstract Reasoning**: Instead of detailing every internal thought, abstract the reasoning into a clear rationale for decisions.
*   **
Decision Justification**: Provide a clear, concise justification for key decisions, focusing on the 'what' and 'why' rather than the 'how' of the internal thought process.

## 9. Skill Architecture Overview

The redesigned skill will operate as a meta-cognitive layer, guiding the agent through a series of structured prompts and checkpoints. It will not directly execute code or manipulate external tools, but rather instruct the agent on *how* to approach a problem and *what* information to extract or produce at each stage.

| Component | Description | Agent Interaction |
| :-------- | :---------- | :---------------- |
| **Problem Definition Module** | Guides the agent to clarify the problem statement, identify constraints, and define success criteria. | Agent provides initial problem, receives structured questions for clarification. |
| **Decomposition & Planning Module** | Assists in breaking down complex problems into manageable sub-problems and creating a step-by-step action plan. | Agent receives prompts to decompose, then outlines steps and dependencies. |
| **Execution & Verification Module** | Directs the agent to execute a planned step, then critically evaluate its outcome against predefined criteria. | Agent executes a step, then reports results and answers verification questions. |
| **Reflection & Refinement Module** | Facilitates iterative learning, allowing the agent to adjust plans, update assumptions, and address new insights or obstacles. | Agent receives feedback prompts, adjusts plan, and re-evaluates. |
| **Assumption & Risk Tracker** | A persistent component that prompts the agent to log and update assumptions and risks throughout the workflow. | Agent is prompted to add/update assumptions and risks at critical junctures. |
| **Decision Summarizer** | Guides the agent to articulate key decisions, their rationale, and alternatives considered, without exposing raw thought processes. | Agent receives prompts to summarize decisions made. |
| **Final Synthesis Module** | Helps the agent consolidate all findings and present a comprehensive, verified solution to the original problem. | Agent synthesizes all intermediate results into a final report. |

This architecture ensures that the skill provides maximum guidance while maintaining the agent's autonomy and preventing the leakage of internal reasoning. The `SKILL.md` will serve as the primary interface, containing the detailed instructions and prompts for each module.
