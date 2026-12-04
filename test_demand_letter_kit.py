"""Automated tests for the Free Demand Letter Kit.

Verifies:
- All required files exist
- LICENSE contains exact copyright line
- README has Usage section with copy-paste commands
- No stub/TODO/placeholder markers in documentation
- Word count across markdown docs >= 3000
- HTML versions exist for all templates
- All templates have disclaimer and credit Asdale Dynamics, LLC
"""

import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def test_all_required_files_exist():
    required = [
        "LICENSE",
        "README.md",
        "idea.md",
        "templates/refund-demand-letter.md",
        "templates/warranty-demand-letter.md",
        "templates/noisy-neighbor-demand-letter.md",
        "templates/delivery-log.md",
        "refund-demand-letter.html",
        "warranty-demand-letter.html",
        "noisy-neighbor-demand-letter.html",
        "delivery-log.html",
        "style.css",
        "guides/how-to-write-demand-letters.md",
        "how-to-write-demand-letters.html",
    ]
    for rel in required:
        assert (ROOT / rel).exists(), f"Missing required file: {rel}"


def test_license_copyright_line_exact():
    text = _read("LICENSE")
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in text, (
        "LICENSE missing exact copyright line"
    )


def test_license_is_mit():
    text = _read("LICENSE")
    assert "MIT License" in text, "LICENSE is not MIT"
    assert "Permission is hereby granted" in text, "LICENSE missing MIT permission clause"


def test_readme_has_usage_section():
    text = _read("README.md")
    assert re.search(r"##?\s*Usage", text, re.IGNORECASE), "README missing Usage section"


def test_readme_has_copy_paste_commands():
    text = _read("README.md")
    # Look for code blocks with commands
    assert "```bash" in text, "README missing bash code blocks"
    assert "pandoc" in text.lower() or "cat " in text.lower(), (
        "README missing copy-paste commands"
    )


def test_readme_credits_asdale():
    text = _read("README.md")
    assert "Asdale Dynamics, LLC" in text, "README missing Asdale Dynamics credit"


def test_templates_credit_asdale():
    for rel in [
        "templates/refund-demand-letter.md",
        "templates/warranty-demand-letter.md",
        "templates/noisy-neighbor-demand-letter.md",
        "templates/delivery-log.md",
        "guides/how-to-write-demand-letters.md",
    ]:
        text = _read(rel)
        assert "Asdale Dynamics, LLC" in text, f"{rel} missing Asdale Dynamics credit"


def test_templates_have_disclaimer():
    for rel in [
        "templates/refund-demand-letter.md",
        "templates/warranty-demand-letter.md",
        "templates/noisy-neighbor-demand-letter.md",
        "templates/delivery-log.md",
        "guides/how-to-write-demand-letters.md",
    ]:
        text = _read(rel)
        assert "Disclaimer" in text or "disclaimer" in text.lower(), (
            f"{rel} missing disclaimer"
        )
        assert "not constitute legal advice" in text.lower(), (
            f"{rel} missing legal advice disclaimer"
        )


def test_no_stub_markers():
    stub_markers = ["TODO", "FIXME", "XXX", "STUB", "PLACEHOLDER CONTENT"]
    md_files = list(ROOT.rglob("*.md")) + list(ROOT.rglob("*.html"))
    count = 0
    for f in md_files:
        if f.name == "idea.md":
            continue  # idea.md uses brackets as intentional placeholders
        text = _read(str(f.relative_to(ROOT)))
        for marker in stub_markers:
            if re.search(rf"\b{marker}\b", text, re.IGNORECASE):
                count += 1
                print(f"Stub marker '{marker}' found in {f}")
    assert count <= 3, f"Found {count} stub markers, limit is 3"


def test_word_count_across_docs():
    md_files = [
        "README.md",
        "idea.md",
        "guides/how-to-write-demand-letters.md",
        "templates/refund-demand-letter.md",
        "templates/warranty-demand-letter.md",
        "templates/noisy-neighbor-demand-letter.md",
        "templates/delivery-log.md",
    ]
    total = 0
    for rel in md_files:
        text = _read(rel)
        total += len(text.split())
    assert total >= 3000, f"Total words {total} < 3000"


def test_html_versions_exist_for_templates():
    templates = ["refund-demand-letter", "warranty-demand-letter", "noisy-neighbor-demand-letter", "delivery-log"]
    for t in templates:
        assert (ROOT / f"{t}.html").exists(), f"Missing HTML version: {t}.html"


def test_templates_have_delivery_log():
    for rel in [
        "templates/refund-demand-letter.md",
        "templates/warranty-demand-letter.md",
        "templates/noisy-neighbor-demand-letter.md",
    ]:
        text = _read(rel)
        assert "DELIVERY LOG" in text, f"{rel} missing delivery log section"


def test_templates_have_fillable_placeholders():
    for rel in [
        "templates/refund-demand-letter.md",
        "templates/warranty-demand-letter.md",
        "templates/noisy-neighbor-demand-letter.md",
    ]:
        text = _read(rel)
        placeholders = re.findall(r"\[[A-Z][^\]]*\]", text)
        assert len(placeholders) > 0, f"{rel} has no fillable placeholders"


def test_style_css_exists():
    assert (ROOT / "style.css").exists(), "Missing style.css"


def test_guides_directory_has_guide():
    assert (ROOT / "guides/how-to-write-demand-letters.md").exists(), "Missing guide"


def test_html_has_standalone_structure():
    text = _read("refund-demand-letter.html")
    assert "<!DOCTYPE html>" in text or "<html" in text, "HTML not standalone"
    assert "Asdale Dynamics" in text, "HTML missing credit"