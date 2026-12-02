from __future__ import annotations

import json
import sys
try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10
    import tomli as tomllib
from pathlib import Path

SRC_ROOT = Path(__file__).resolve().parent.parent
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

import server.main as sm  # noqa: E402


def test_versions_and_dependencies_aligned():
    pyproject = tomllib.loads((SRC_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    manifest = json.loads((SRC_ROOT / "manifest.json").read_text(encoding="utf-8"))
    security = (SRC_ROOT / "SECURITY.md").read_text(encoding="utf-8")

    version = manifest["version"]
    assert pyproject["project"]["version"] == version
    assert f"| {version}" in security

    deps = pyproject["project"]["dependencies"]
    assert any(d.startswith("mcp[cli]") and "<2" in d for d in deps)
    assert any(d.startswith("python-docx") for d in deps)


def test_all_skills_and_agents_exist_and_consistent():
    for case_type in sm.CASE_TYPES:
        skill = SRC_ROOT / "skills" / f"{case_type}-draft" / "SKILL.md"
        assert skill.is_file(), f"Missing skill for {case_type}"

    for agent in sm.AGENT_NAMES:
        agent_md = SRC_ROOT / "agents" / agent / f"{agent}.md"
        assert agent_md.is_file(), f"Missing agent {agent}"
        text = agent_md.read_text(encoding="utf-8")
        assert "deed-facts.md" not in text
        assert "deed-config.md" not in text
        assert "${CLAUDE_PLUGIN_ROOT}" not in text


def test_no_false_privacy_firewall_claims():
    forbidden = [
        "Three-layer privacy firewall",
        "three-layer privacy firewall",
        "Zero data leaves",
        "never leaves your machine",
        "LLM-blind",
    ]
    for rel in ["PRIVACY.md", "README.md", "manifest.json", "SAMPLE-CASES/README.md"]:
        content = (SRC_ROOT / rel).read_text(encoding="utf-8")
        for phrase in forbidden:
            assert phrase not in content, f"Forbidden privacy claim {phrase!r} found in {rel}"
