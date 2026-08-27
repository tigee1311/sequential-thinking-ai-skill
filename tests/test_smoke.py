"""Smoke tests: the skill file is valid and every core step runs end to end."""

import json
import os
import re
import subprocess
import sys

import pytest
import yaml

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO_ROOT)

import sequential_thinking_core as core  # noqa: E402

CORE_SCRIPT = os.path.join(REPO_ROOT, "sequential_thinking_core.py")
SKILL_MD = os.path.join(REPO_ROOT, "SKILL.md")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def _load_frontmatter():
    with open(SKILL_MD, encoding="utf-8") as fh:
        text = fh.read()
    assert text.startswith("---\n"), "SKILL.md must open with a YAML frontmatter block"
    _, front, body = text.split("---\n", 2)
    return yaml.safe_load(front), body


def test_skill_frontmatter_is_valid():
    front, body = _load_frontmatter()
    assert isinstance(front, dict)
    assert NAME_RE.match(front["name"]), f"invalid skill name: {front['name']!r}"
    assert front["name"] == os.path.basename(REPO_ROOT)
    assert 0 < len(front["description"]) <= 1024
    assert body.strip(), "SKILL.md must have a body after the frontmatter"


def test_skill_referenced_files_exist():
    _, body = _load_frontmatter()
    for path in ("sequential_thinking_core.py", "backtests/evaluator.py",
                 "backtests/test_prompts.json", "BACKTEST_REPORT.md"):
        assert path in body
        assert os.path.exists(os.path.join(REPO_ROOT, path))


@pytest.mark.parametrize("step", core.STEPS)
def test_cli_step_runs(step):
    result = subprocess.run(
        [sys.executable, CORE_SCRIPT,
         "--problem_statement", '{"action": "Inspect the logs"}',
         "--current_step", step,
         "--context", '{"iterations": []}'],
        capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert payload["status"] != "error"


def test_cli_rejects_unknown_step():
    result = subprocess.run(
        [sys.executable, CORE_SCRIPT, "--problem_statement", "x", "--current_step", "nope"],
        capture_output=True, text=True,
    )
    assert result.returncode != 0
    assert "invalid choice" in result.stderr


def test_cli_rejects_bad_context():
    result = subprocess.run(
        [sys.executable, CORE_SCRIPT, "--problem_statement", "x",
         "--current_step", "understand", "--context", "not-json"],
        capture_output=True, text=True,
    )
    assert result.returncode == 2
    assert "must be a JSON object" in result.stderr


def test_execute_accepts_dict_json_and_plain_plan():
    for plan in ({"action": "Do it"}, json.dumps({"action": "Do it"}), "Do it"):
        out = core.execute_and_reflect(plan, {})
        assert out["status"] == "executed_and_reflected"
        assert out["plan_executed"]["action"] == "Do it"


def test_synthesize_keeps_problem_and_results_distinct():
    out = core.synthesize_and_conclude({"step1": "done"}, "Original problem")
    assert out["initial_problem"] == "Original problem"
    assert out["all_intermediate_results"] == {"step1": "done"}


def test_backtest_prompts_are_well_formed():
    with open(os.path.join(REPO_ROOT, "backtests", "test_prompts.json")) as fh:
        tasks = json.load(fh)
    assert len(tasks) == 20
    assert len({t["id"] for t in tasks}) == len(tasks)
    for task in tasks:
        assert task["category"] and task["prompt"]
