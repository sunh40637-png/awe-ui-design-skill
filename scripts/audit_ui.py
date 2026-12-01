#!/usr/bin/env python3
"""AWE iOS Design System Compliance Auditor. Exit 0 = PASS, 1 = FAIL."""
import re
import sys
from pathlib import Path

ALLOWED_RADII = {0, 2, 4, 6, 8, 12, 16, 9999}
ALLOWED_SPACING = {0, 1, 2, 5, 10, 15, 20, 25, 30, 35}
IOS_EXEMPT = {27, 31, 32, 34, 44, 48, 49, 51, 52, 68, 83, 88, 134, 375, 812}


def audit_html(file_path: Path) -> int:
    text = file_path.read_text(encoding="utf-8")
    styles = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", text, flags=re.DOTALL | re.IGNORECASE))
    usage = re.sub(r":root\s*\{[^}]*\}", "", styles, flags=re.DOTALL)
    usage = re.sub(r"/\*.*?\*/", "", usage, flags=re.DOTALL)
    errors = []

    if re.search(r"prefers-color-scheme\s*:\s*dark", text, re.I):
        errors.append("[DarkMode] Forbidden dark mode rule.")
    if "PingFang SC" not in text:
        errors.append("[Typography] Missing PingFang SC.")
    if "SF Pro" not in text and "-apple-system" not in text:
        errors.append("[Typography] Missing SF Pro.")
    if "375px" not in text and "375" not in text:
        errors.append("[Viewport] Missing 375px width.")
    if re.findall(r"#[0-9a-fA-F]{3,8}\b", usage):
        errors.append("[Colors] Hardcoded hex color outside :root.")
    if re.findall(r"rgba?\([^)]+\)", usage, re.I):
        errors.append("[Colors] Hardcoded rgba color outside :root.")
    for m in re.finditer(r"border-radius\s*:\s*([^;]+);", usage):
        for px in re.findall(r"(\d+)px", m.group(1)):
            if int(px) not in ALLOWED_RADII:
                errors.append(f"[Radius] Unauthorized {px}px.")
    for prop in ("gap", "padding", "padding-top", "padding-bottom", "padding-left", "padding-right",
                 "margin", "margin-top", "margin-bottom", "margin-left", "margin-right"):
        for m in re.finditer(rf"\b{prop}\s*:\s*([^;]+);", usage):
            for px in re.findall(r"(\d+)px", m.group(1)):
                if int(px) not in ALLOWED_SPACING and int(px) not in IOS_EXEMPT:
                    errors.append(f"[Spacing] Unauthorized {prop}: {px}px.")

    token_refs = len(re.findall(r"var\(--awe-[a-z0-9-]+\)", usage))
    print(f"=== AWE Audit: {file_path.name} | Token refs: {token_refs} | Errors: {len(errors)} ===")
    for e in errors:
        print("  -", e)
    print("RESULT:", "PASS" if not errors else "FAIL")
    return 0 if not errors else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 audit_ui.py <path-to-html>")
        sys.exit(2)
    sys.exit(audit_html(Path(sys.argv[1])))
