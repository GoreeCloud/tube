"""Verify repository planning baseline, not application implementation."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md", "AGENTS.md", "LICENSE", "docs/ROADMAP.md",
    "docs/FEATURES.md", "docs/OBJECTIVES.md", "docs/CHANGELOGS.md",
    "docs/IMPLEMENTED FEATURES.md", "docs/PLANNED FEATURES.md",
    "docs/COMPETITIVE-OBJECTIVES.md", "docs/INTEGRATIONS.md",
    "docs/ARCHITECTURE.md", "docs/SECURITY.md", "docs/LICENSE-REVIEW.md",
    "docs/UPSTREAM-AUDIT.md", "docs/PROVIDER-CONTRACT.md",
    "docs/DEPENDENCY-ADMISSION.md", "docs/DEPENDENCY-SECURITY.md",
    "docs/SOURCE-PROVENANCE.md", "docs/PLAYBACK-ACCEPTANCE.md", "docs/NATIVE-DEPENDENCIES.md",
)
for name in REQUIRED:
    path = ROOT / name
    assert path.is_file() and not path.is_symlink(), name
    text = path.read_text(encoding="utf-8")
    assert len(text.strip()) > 60, name
    if name.endswith(".md"):
        assert re.search(r"Internal document revision: rev\.\d+", text), name
        assert "Last edited:" in text, name
assert "GNU GENERAL PUBLIC LICENSE" in (ROOT / "LICENSE").read_text()
assert "GPL-3.0-or-later" in (ROOT / "README.md").read_text()
assert "CleanPlay" in (ROOT / "docs/PLANNED FEATURES.md").read_text()
assert "CleanPlay" in (ROOT / "docs/PROVIDER-CONTRACT.md").read_text()
audit = (ROOT / "docs/UPSTREAM-AUDIT.md").read_text()
assert len(re.findall(r"/tree/[0-9a-f]{40}\)", audit)) == 6
assert len(re.findall(r"`[0-9a-f]{64}`", audit)) == 6
print(f"PASS: {len(REQUIRED)} required records, six upstream review revisions and license digests")
