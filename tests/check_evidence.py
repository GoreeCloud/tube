"""Validate planning evidence only; never execute candidate dependencies."""
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

def require(condition, message):
    if not condition:
        raise ValueError(message)

def digest(value, size=64):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{%d}" % size, value) is not None

def load(name, owner):
    p = ROOT / "docs/evidence" / name
    require(p.is_file() and not p.is_symlink(), name)
    data = p.read_bytes()
    require(len(data) <= 2_000_000, "evidence size")
    h = hashlib.sha256(data).hexdigest()
    doc = (ROOT / "docs" / owner).read_text()
    require(h in doc and "evidence/" + name in doc, "evidence/document hash mismatch: " + name)
    def unique(pairs):
        out = {}
        for k, v in pairs:
            require(k not in out, "duplicate JSON key: " + k)
            out[k] = v
        return out
    return json.loads(data, object_pairs_hook=unique)

def validate_inventory(x):
    require(x["status"] == "incomplete_candidate_not_resolved_sbom", "inventory admission status")
    rows = x["components"]
    ids = {r["coordinate"] + "@" + r["version"] for r in rows}
    require(len(rows) == len(ids) == 9, "component identity/count")
    require(all(digest(r["local_jar_sha256"]) and r["admission"] == "pending" for r in rows), "candidate hash/admission")
    edges = {(e["from"], e["to"]) for e in x["declared_edges"]}
    require(len(edges) == len(x["declared_edges"]) == 9, "edge count")
    require(all(a in ids and b in ids for a, b in edges), "dangling dependency edge")

def validate_source(x):
    require(x["status"] == "candidate_only_not_admitted", "source admission")
    require(set(x["components"]) == {"extractor", "nanojson"}, "source identities")
    for key, expected, matches, exceptions in [("extractor",503,362,2),("nanojson",21,15,0)]:
        c = x["components"][key]
        r, s = c["source_file_review"], c["published_sources_review"]
        paths = {f["path"]: f for f in r["files"]}
        require(r["selected"] == r["verified"] == len(r["files"]) == len(paths) == expected, "source file count")
        require(not r["missing"] and not r["mismatches"], "source verification exceptions")
        require(all(digest(f["sha256"]) and digest(f["git_blob"],40) for f in paths.values()), "source digests")
        counts = Counter((f["scope"], f["notice"]) for f in paths.values())
        require(counts == {(a["scope"], a["notice"]): a["count"] for a in r["counts"]}, "notice counts")
        require(r["commit"] == s["commit"] == c["jitpack_build_record"]["commit"] and digest(r["commit"],40), "pinned commit")
        require(s["matched"] == len(s["matches"]) == matches and len(s["unmatched"]) == exceptions, "published source counts")
        require(s["source_file_count"] == matches + exceptions and not s["different"] and not s["ambiguous"], "published source exceptions")
        require(len({a["jar_path"] for a in s["matches"]}) == matches and all(a["source_path"] in paths for a in s["matches"]), "published source paths")
        require(digest(c["repeat_binary_sha256"]), "binary digest")

def validate_plan(x):
    require(x["status"] == "planning_only", "plan status")
    rows = x["cases"]
    require(len(rows) == len({r["id"] for r in rows}) == 28, "case count/identity")
    require(Counter(r["area"] for r in rows) == {"cleanplay":12,"player":6,"tv":6,"security":4}, "case area counts")
    require(all(r["status"] == "planned_not_executed" and r["input"] and r["expected"] and r["platform"] in ("Both","TV") for r in rows), "case status/content")

def validate_native(x):
    require(x["status"] == "candidate_only_not_admitted", "native admission")
    rows = x["components"]
    expected = {"androidx.media3:media3-exoplayer":"1.11.2","androidx.media3:media3-session":"1.11.2","androidx.media3:media3-ui":"1.11.2","androidx.tv:tv-material":"1.1.0"}
    require(len(rows) == 4 and {r["coordinate"]:r["version"] for r in rows} == expected, "native coordinate/version")
    require(all(r["admission"] == "pending_consumer_build" and r["archive_ok"] is True and r["sha256_sidecar_matches"] is True and r["sha1_sidecar_matches"] is True and all(digest(r[k]) for k in ("aar_sha256","pom_sha256","metadata_sha256")) for r in rows), "native evidence/admission")

def main():
    pairs = [
      (validate_inventory,load("extractor-v0.27.2-candidate-inventory.json","DEPENDENCY-SECURITY.md")),
      (validate_source,load("extractor-nanojson-source-provenance.json","SOURCE-PROVENANCE.md")),
      (validate_plan,load("playback-acceptance-plan.json","PLAYBACK-ACCEPTANCE.md")),
      (validate_native,load("native-playback-artifacts.json","NATIVE-DEPENDENCIES.md")),
    ]
    for validator, data in pairs:
        validator(data)
    mutations = [
      (pairs[0],lambda x:x["declared_edges"][0].update(to="missing@0")),
      (pairs[0],lambda x:x["components"][0].update(admission="approved")),
      (pairs[1],lambda x:x["components"]["extractor"]["source_file_review"]["files"][0].update(sha256="bad")),
      (pairs[1],lambda x:x["components"]["nanojson"]["published_sources_review"].update(matched=99)),
      (pairs[2],lambda x:x["cases"][0].update(status="passed")),
      (pairs[2],lambda x:x["cases"][1].update(id=x["cases"][0]["id"])),
      (pairs[3],lambda x:x["components"][0].update(sha256_sidecar_matches=False)),
      (pairs[3],lambda x:x["components"][0].update(admission="approved")),
    ]
    for (validator, original), change in mutations:
        bad = deepcopy(original)
        change(bad)
        try:
            validator(bad)
        except ValueError:
            continue
        raise ValueError("invalid evidence accepted: " + validator.__name__)
    print("PASS: four evidence manifests, linked SHA-256, counts, references, admission states; eight negative mutations rejected")

if __name__ == "__main__":
    main()
