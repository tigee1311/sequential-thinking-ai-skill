# Sequential Thinking Skill for AI Agents

![Sequential Thinking Banner](https://img.shields.io/badge/AI%20Agent%20Skill-Structured%20Problem%20Solving-blueviolet?style=for-the-badge)

## 🌟 Overview

Welcome to the **Sequential Thinking Skill**, a robust and innovative meta-cognitive tool designed to significantly enhance the problem-solving, debugging, and reasoning capabilities of AI agents. This skill provides a structured, progressive framework that guides AI through complex challenges, ensuring systematic analysis, iterative refinement, and verifiable outcomes. It transforms AI agents from reactive tools into proactive, strategic cognitive partners capable of tackling the most demanding tasks.

In the rapidly evolving landscape of AI, the ability to approach problems with clarity, avoid common pitfalls, and produce reliable results is paramount. The Sequential Thinking skill fills this critical gap by enforcing a disciplined workflow that promotes deep understanding, logical decomposition, and rigorous verification at every stage.

## ✨ Features

*   **Structured Problem Solving**: Implements a clear, step-by-step methodology for addressing complex tasks, from initial understanding to final synthesis.
*   **Iterative Refinement & Self-Correction**: Encourages continuous reflection, adaptation, and adjustment of plans based on feedback and new information, preventing circular reasoning.
*   **Enhanced Decision Making**: Provides a framework for logical progression, reducing errors and improving outcome quality through explicit decision checkpoints and rationale summarization.
*   **Robustness & Reliability**: Incorporates mechanisms for tracking assumptions and risks, defining clear verification criteria, and preventing hallucination.
*   **Broad Compatibility**: Designed with the open Agent Skills specification, ensuring compatibility with a wide range of AI agents (e.g., Claude, Codex, Gemini CLI), fostering a collaborative ecosystem.
*   **Community-Driven & Developer-Friendly**: Easy to integrate and extend, with a clear `SKILL.md` providing detailed instructions and a `CONTRIBUTING.md` for community engagement.
*   **Private Chain-of-Thought Protection**: Guides agents to produce concise, actionable summaries of decisions and progress without exposing internal reasoning processes.

## 🚀 Getting Started

### Prerequisites

To utilize this skill, your AI agent must support the [Agent Skills specification](https://agentskills.io/home) and be capable of executing Python scripts.

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/tigee1311/sequential-thinking-ai-skill.git
    cd sequential-thinking-ai-skill
    ```
2.  **Integrate with your AI Agent**: Follow your AI agent's specific instructions for adding new skills. Typically, this involves pointing your agent to the `sequential-thinking-ai-skill` directory or directly to the `SKILL.md` file.

### Usage

Once installed, your AI agent can invoke the Sequential Thinking skill by providing a problem statement that meets its trigger conditions. The skill will then guide the agent through a structured process:

1.  **Understand and Define the Problem**: Clarify the core goal, constraints, and initial assumptions.
2.  **Decompose and Plan**: Break down the problem into manageable sub-problems and outline a high-level action plan.
3.  **Execute and Verify**: Perform actions for the current step and rigorously confirm outcomes against defined criteria.
4.  **Reflect and Refine**: Evaluate results, update assumptions/risks, and adjust the overall plan iteratively.
5.  **Synthesize and Conclude**: Consolidate all findings into a comprehensive, verifiable solution.

**Example Prompt for your AI Agent**:

```
"Using the 'Sequential Thinking' skill, help me devise a strategy to reduce cloud infrastructure costs by 20% within the next quarter. Start by understanding the problem, then break it down into actionable steps, tracking assumptions and risks."
```

## 🛠️ Development & Verification

The skill and its backtest harness use only the Python standard library — there are no
runtime dependencies and **no API key is required** to run anything in this repository.
The `dev` extra pulls in `pytest` and `PyYAML` for the test suite only.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

pytest                          # smoke tests: SKILL.md validity + every CLI step
python backtests/evaluator.py   # structural backtest over backtests/test_prompts.json
```

Run a single step of the bundled helper script directly:

```bash
python sequential_thinking_core.py \
  --current_step breakdown \
  --problem_statement "Reduce cloud infrastructure costs by 20% this quarter" \
  --context '{}'
```

See `BACKTEST_REPORT.md` for what the backtest score does and does not measure.

## 💡 Why This Skill?

Many AI agents excel at generating content or answering direct questions but often struggle with complex, multi-step problem-solving that demands iterative refinement, strategic planning, and robust verification. The Sequential Thinking skill addresses this by providing a robust framework for your agent to tackle challenges that require more than a single-shot response. It instills a disciplined approach, enabling agents to navigate uncertainty, avoid common cognitive biases, and produce consistently reliable results, making them true cognitive partners in demanding workflows.

## 🤝 Contributing

We welcome and encourage contributions to the Sequential Thinking Skill! Whether it's improving the core logic, adding more sophisticated examples, or enhancing the documentation, your input is invaluable to the community. Please refer to our `CONTRIBUTING.md` for detailed guidelines on how to get involved.

## 📄 License

This project is licensed under the MIT License - see the `LICENSE` file for details.

## 📞 Contact

For questions, feedback, or collaboration, please open an issue on GitHub or reach out to community@sequential-thinking.org.
