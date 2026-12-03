"""TAXONOMY.md is generated from knowledge-base/taxonomy.json and must not drift from it."""
import sys

from conftest import ROOT

sys.path.insert(0, str(ROOT / "tools" / "taxonomy"))
import render_taxonomy as rt  # noqa: E402


def test_taxonomy_md_is_current():
    assert (ROOT / "TAXONOMY.md").read_text(encoding="utf-8") == rt.render()
