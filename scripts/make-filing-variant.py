#!/usr/bin/env python3
"""Produce the ethereum/ERCs filing copy (ercs-pr-package/ERCS/erc-8434.md) from ERCS/erc-aid.md.

Until 2026-11-26 the filing copy was a rewritten variant: ERC-8419 (KYA Framework), ERC-8338 (Token-Bound
Executable Skills) and ERC-8414 (Token-Bound Task Tenders) were still open PRs, their files did not exist on
ethereum/ERCs master, and eipw rejects an `ERC-NNNN` token that is not a link to an existing file. The three
proposals are now merged, so the filing copy is the source text verbatim. The script remains the single
command that refreshes the package and checks the invariants the filing depends on.
"""
import re, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / "ERCS" / "erc-aid.md").read_text()
s = src

problems = []
# 1. no placeholder number anywhere
if "9999" in s:
    problems.append("placeholder 9999 present")
# 2. every ERC/EIP number mentioned in the body is linked at least once (eipw markdown-link-first)
body = s.split("---", 2)[2]
mentioned = set(re.findall(r"\b(?:ERC|EIP)-(\d+)\b", body))
linked = set(re.findall(r"\[(?:ERC|EIP)-(\d+)\]\(\./eip-\1\.md\)", body))
unlinked = sorted(int(n) for n in mentioned - linked - {"8434"})
if unlinked:
    problems.append(f"mentioned but never linked: {unlinked}")
# 3. preamble `requires` entries are all referenced in the body (155 appears as the CAIP-2 namespace `eip155`)
req = re.search(r"^requires: (.*)$", s, re.M).group(1).split(", ")
missing = [n for n in req if n not in mentioned and f"eip{n}" not in body]
if missing:
    problems.append(f"requires entries not referenced in body: {missing}")
# 4. asset links use the eip-8434 directory name that the ERCs repository serves
if "../assets/erc-" in body:
    problems.append("asset link uses ../assets/erc-… (must be ../assets/eip-8434/…)")
if problems:
    sys.exit("filing invariants violated:\n  " + "\n  ".join(problems))

out = root / "ercs-pr-package" / "ERCS" / "erc-8434.md"
out.write_text(s)
print("wrote", out, len(s), "bytes (verbatim copy of ERCS/erc-aid.md)")

# ---- assets: mirror assets/erc-aid and tools/ into the package, minus what never enters the filing ----------------
# Excluded: the optional OpenTimestamps verifier and its fixtures (contributed, optional), and contributed example fixtures.
import shutil
EXCLUDE_NAMES = {"OTS-README.md", "ots-proof.json", "ots-timing.json", "verifiers"}
def copy_tree(src: pathlib.Path, dst: pathlib.Path, rel=""):
    for item in sorted(src.iterdir()):
        if item.name in EXCLUDE_NAMES:
            continue
        target = dst / item.name
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            copy_tree(item, target)
        else:
            shutil.copyfile(item, target)
pkg_assets = root / "ercs-pr-package" / "assets" / "erc-8434"
if pkg_assets.exists():
    shutil.rmtree(pkg_assets)
pkg_assets.mkdir(parents=True)
copy_tree(root / "assets" / "erc-aid", pkg_assets)
(pkg_assets / "tools").mkdir()
copy_tree(root / "tools", pkg_assets / "tools")
n = sum(1 for _ in pkg_assets.rglob("*") if _.is_file())
print("mirrored assets ->", pkg_assets, n, "files")
