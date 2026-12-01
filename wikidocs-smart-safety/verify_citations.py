#!/usr/bin/env python3
"""ARS Citation Verification Script (academic-research-skills Phase A / /ars-citation-check).
Verifies every mapped academic DOI live against the Crossref REST API to guarantee
0 fabricated citations and exact bibliographic metadata.
"""
import json
import sys
import urllib.parse
import urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

DOIS = [
    ("Ch1", "10.1016/j.ssci.2018.06.012"),
    ("Ch1", "10.1016/j.ssci.2022.105802"),
    ("Ch2", "10.3390/app13074598"),
    ("Ch2", "10.3390/s24154993"),
    ("Ch3", "10.1109/JSEN.2024.3496905"),
    ("Ch3", "10.1016/j.ssci.2023.106313"),
    ("Ch3", "10.1145/3570731"),
    ("Ch4", "10.1016/j.autcon.2023.105227"),
    ("Ch4", "10.1016/j.autcon.2022.104252"),
    ("Ch5", "10.3390/s22207953"),
    ("Ch5", "10.3390/s24051405"),
    ("Ch6", "10.1016/j.ssci.2024.106598"),
    ("Ch6", "10.1093/annweh/wxae057"),
    ("Ch7", "10.3389/fhumd.2024.1473893"),
    ("Ch7", "10.3390/s22239376"),
    ("Ch8", "10.1016/j.autcon.2025.106510"),
    ("Ch8", "10.1108/ECAM-08-2024-1143"),
    ("Ch8", "10.1007/978-981-96-8769-5_29"),
]

verified = []
failed = []

for ch, doi in DOIS:
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
    req = urllib.request.Request(url, headers={"User-Agent": "ARS-BookBlueprint-Verifier/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))["message"]
            title = (data.get("title") or ["N/A"])[0].replace("\n", " ").strip()
            authors_raw = data.get("author") or []
            if len(authors_raw) == 0:
                authors = "Unknown"
            elif len(authors_raw) <= 2:
                authors = ", ".join(
                    f"{a.get('family', '')}, {a.get('given', '')[:1]}." for a in authors_raw
                )
            else:
                first = authors_raw[0]
                authors = f"{first.get('family', '')}, {first.get('given', '')[:1]}. et al."
            container = (data.get("container-title") or ["N/A"])[0]
            year = None
            for k in ("published-print", "published-online", "issued", "created"):
                parts = data.get(k, {}).get("date-parts", [[None]])[0]
                if parts and parts[0]:
                    year = parts[0]
                    break
            verified.append({
                "chapter": ch,
                "doi": doi,
                "authors": authors,
                "year": year,
                "title": title,
                "venue": container,
                "status": "VERIFIED_CROSSREF",
            })
            print(f"[PASS] {ch} | {doi} | {authors} ({year}) | {container} | {title}")
    except Exception as exc:
        failed.append({"chapter": ch, "doi": doi, "error": str(exc)})
        print(f"[FAIL] {ch} | {doi} | {exc}")

print("-" * 70)
print(f"TOTAL: {len(DOIS)} | VERIFIED: {len(verified)} | FAILED: {len(failed)}")
with open("wikidocs-smart-safety/citation_verification_receipt.json", "w", encoding="utf-8") as f:
    json.dump({"verified": verified, "failed": failed}, f, ensure_ascii=False, indent=2)
if failed:
    sys.exit(1)
