"""Validate the recorded portfolio package; does not test live websites."""
import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidence" / "2026-12-16"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-manifest", action="store_true",
                        help="Record hashes only after reviewing the screenshots")
    args = parser.parse_args()
    shots = sorted(EVIDENCE.glob("*.jpg"))
    manifest_path = EVIDENCE / "SHA256.json"
    actual = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in shots}
    if args.write_manifest:
        manifest_path.write_text(json.dumps(actual, indent=2) + "\n", encoding="utf-8")
    errors = []
    rows = list(csv.DictReader((ROOT / "catalog.csv").open(encoding="utf-8", newline="")))
    if len(rows) != 145 or len({r["URL"] for r in rows}) != 145:
        errors.append("Expected 145 unique public catalog URLs")
    reviewed = [r for r in rows if r["Verification status"].startswith("Bounded browser review")]
    if len(reviewed) != 6:
        errors.append("Expected six explicitly reviewed catalog entries")
    observations = json.loads((EVIDENCE / "browser-observations.json").read_text(encoding="utf-8"))
    if len(observations["sites"]) != 6 or len(observations["navigation"]) != 6:
        errors.append("Expected six homepage and navigation observations")
    for site in observations["sites"]:
        if site["desktop"]["viewport"] != {"width": 1280, "height": 720}:
            errors.append("Unexpected desktop dimensions: " + site["slug"])
        if site["mobile"]["viewport"] != {"width": 390, "height": 844}:
            errors.append("Unconfirmed mobile dimensions: " + site["slug"])
        for mode in ("desktop", "mobile"):
            if not (EVIDENCE / (site["slug"] + "-" + mode + ".jpg")).is_file():
                errors.append("Missing screenshot: " + site["slug"] + " " + mode)
        if not (ROOT / "case-studies" / (site["slug"] + ".md")).is_file():
            errors.append("Missing case study: " + site["slug"])
    if len(shots) != 13:
        errors.append("Expected thirteen screenshots")
    for shot in shots:
        if not shot.read_bytes().startswith(b"\xff\xd8"):
            errors.append("Screenshot is not JPEG: " + shot.name)
    if not manifest_path.exists() or json.loads(manifest_path.read_text(encoding="utf-8")) != actual:
        errors.append("Screenshot hashes do not match the reviewed manifest")
    for page in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
            if "://" in target or target.startswith(("#", "mailto:", "tel:")):
                continue
            local = (page.parent / target.split("#", 1)[0]).resolve()
            if not local.is_relative_to(ROOT) or not local.exists():
                errors.append("Invalid local link: " + str(page.relative_to(ROOT)) + " -> " + target)
    print(json.dumps({"scope": "Recorded package integrity; no live-site or delivery verification",
                      "catalog_entries": len(rows), "reviewed_entries": len(reviewed),
                      "screenshots": len(shots), "errors": errors,
                      "passed": not errors}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
