"""The plugin commands must call real scripts with the exact line written in their Markdown."""
import re
import subprocess
import sys
from pathlib import Path

import pytest

from conftest import ROOT

COMMANDS = sorted((ROOT / "commands").glob("*.md"))
CODE_BLOCK = re.compile(r'```\npython "([^"]+\.py)"(.*?)\n```', re.S)


def script_and_args(path):
    """The script path inside the command's code block, with the plugin root filled in as Claude Code does."""
    block = CODE_BLOCK.search(path.read_text(encoding="utf-8"))
    assert block, f"{path.name} has no python code block"
    script = Path(block.group(1).replace("${CLAUDE_PLUGIN_ROOT}", str(ROOT)))
    return script, block.group(2).replace("$ARGUMENTS", "").split()


def run(command, *args):
    script, fixed = script_and_args(ROOT / "commands" / command)
    return subprocess.run([sys.executable, str(script), *fixed, *args], capture_output=True, text=True)


@pytest.mark.parametrize("path", COMMANDS, ids=lambda p: p.stem)
def test_command_has_a_description_and_calls_an_existing_script(path):
    assert re.search(r"^description: \S", path.read_text(encoding="utf-8"), re.M)
    assert script_and_args(path)[0].is_file()


def test_check_evidence_flags_the_bad_claim_in_the_tutorial_example():
    claims = ROOT / "docs" / "tutorial-examples" / "evidence" / "claims.json"
    done = run("check-evidence.md", str(claims))
    assert done.returncode == 1
    assert "FAIL manager-wording" in done.stdout


def test_check_citations_never_calls_an_unchecked_id_not_found(tmp_path):
    text = tmp_path / "t.txt"
    text.write_text("See doi:10.1000/xyz123 for details.", encoding="utf-8")
    done = run("check-citations.md", str(text), "--no-network")
    assert done.returncode == 0, done.stderr
    assert "UNVERIFIED" in done.stdout and "NOT_FOUND" not in done.stdout
