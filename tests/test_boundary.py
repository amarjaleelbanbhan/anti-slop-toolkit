"""The Toolkit must run without the data collection platform. Code and tests may not point at its files."""
from conftest import ROOT

PLATFORM_PATHS = ("community-lab", "tools/dataset", "tools/lab", "data/processed", "data/schema", "data/splits", "supabase")


def test_no_code_depends_on_the_data_platform():
    own = {"test_boundary.py"}
    for folder in ("tools", "tests"):
        for path in (ROOT / folder).rglob("*.py"):
            if path.name in own:
                continue
            text = path.read_text(encoding="utf-8")
            for ref in PLATFORM_PATHS:
                assert ref not in text, f"{path.relative_to(ROOT)} refers to {ref}, which belongs to the data platform"
