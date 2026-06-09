name: Sequential Thinking
description: A skill that guides AI agents through a structured, progressive thinking process to solve complex problems. It breaks down tasks into manageable steps, encourages reflection, and refines approaches based on intermediate results.
author: Community Contributor
version: 0.1.0
tags:
  - AI Agent
  - Problem Solving
  - Structured Thinking
  - Workflow Automation
  - Cognitive Aid

instructions: |
  The 'Sequential Thinking' skill helps you approach complex problems systematically. Follow these steps:

  1. **Understand the Problem**: Clearly define the problem statement and its scope. What are the inputs, desired outputs, and any constraints?
  2. **Break Down the Problem**: Decompose the main problem into smaller, more manageable sub-problems or steps. Think about the logical flow.
  3. **Plan Each Step**: For each sub-problem, outline the specific actions or tools required. Consider potential challenges and how to address them.
  4. **Execute and Reflect**: Perform the planned actions for a step. After execution, critically evaluate the results. Did it meet expectations? Are there any new insights or obstacles?
  5. **Iterate and Refine**: Based on the reflection, adjust the plan for the current or subsequent steps. If necessary, revisit earlier steps or re-evaluate the problem breakdown.
  6. **Synthesize and Conclude**: Once all sub-problems are addressed, synthesize the findings to form a comprehensive solution to the original problem. Present the final outcome clearly.

  This skill is designed to be iterative. Do not hesitate to loop back to previous steps if new information or challenges arise.

scripts:
  - path: sequential_thinking_core.py
    description: Core Python script to facilitate the sequential thinking process.
    parameters:
      problem_statement: The initial problem or task to be solved.
      current_step: The current step in the sequential thinking process (e.g., 'understand', 'breakdown', 'plan', 'execute', 'reflect', 'iterate', 'synthesize').
      context: Any relevant context or previous results from the thinking process.
