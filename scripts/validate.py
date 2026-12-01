#!/usr/bin/env python3
"""Validate the repository package without network access or workspace writes."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
MODE_POLICY_PATH = "references/mode-policy.md"
VERIFICATION_POLICY_PATH = "references/verification-policy.md"
REPORT_TEMPLATE_PATH = "references/report-template.md"
SEARCH_PLAYBOOK_PATH = "references/search-playbook.md"
BUNDLED_REFERENCE_PATHS = (
    MODE_POLICY_PATH,
    VERIFICATION_POLICY_PATH,
    REPORT_TEMPLATE_PATH,
    SEARCH_PLAYBOOK_PATH,
)


def require(path: str) -> str:
    file = ROOT / path
    if not file.is_file():
        ERRORS.append(f"missing required file: {path}")
        return ""
    return file.read_text(encoding="utf-8")


skill = require("SKILL.md")
readme = require("README.md")
releases = require("RELEASES.md")
context = require("CONTEXT.md")
verification = require("VERIFICATION.md")
bundled_references = {path: require(path) for path in BUNDLED_REFERENCE_PATHS}
report_template = bundled_references[REPORT_TEMPLATE_PATH]
search_playbook = bundled_references[SEARCH_PLAYBOOK_PATH]


def parse_codex_frontmatter(text: str) -> dict[str, str]:
    """Parse the strict Codex subset: top-level name and folded description only."""
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        ERRORS.append("SKILL.md is missing YAML front matter")
        return {}

    lines = text[4 : text.index("\n---\n", 4)].splitlines()
    parsed: dict[str, str] = {}
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith((" ", "\t")) or ":" not in line:
            ERRORS.append(f"invalid top-level metadata line: {line}")
            return {}
        key, value = (part.strip() for part in line.split(":", 1))
        if key in parsed:
            ERRORS.append(f"duplicate metadata field: {key}")
            return {}
        if value == ">-":
            folded: list[str] = []
            index += 1
            while index < len(lines) and (not lines[index] or lines[index].startswith("  ")):
                folded.append(lines[index].strip())
                index += 1
            parsed[key] = " ".join(part for part in folded if part)
            continue
        parsed[key] = value.strip('"\'')
        index += 1
    return parsed


metadata = parse_codex_frontmatter(skill)
unknown_metadata = set(metadata) - {"name", "description"}
if unknown_metadata:
    ERRORS.append(f"unsupported Codex metadata fields: {', '.join(sorted(unknown_metadata))}")
if metadata.get("name") != "verified-person-research":
    ERRORS.append("SKILL.md metadata has the wrong name")
if not metadata.get("description"):
    ERRORS.append("SKILL.md metadata is missing a description")
if metadata.get("name") and not re.fullmatch(r"[a-z0-9-]{1,64}", metadata["name"]):
    ERRORS.append("SKILL.md name violates Codex naming rules")
if "single established fact" not in metadata.get("description", "").lower():
    ERRORS.append("SKILL.md description must exclude single established facts before activation")


def load_json(path: str) -> object | None:
    try:
        return json.loads(require(path))
    except json.JSONDecodeError as error:
        ERRORS.append(f"invalid JSON in {path}: {error}")
        return None


evals_document = load_json("evals/evals.json")
triggers_document = load_json("evals/trigger-eval.json")

if not isinstance(evals_document, dict):
    ERRORS.append("evals/evals.json root must be an object")
    evals: dict[str, object] = {}
else:
    evals = evals_document

evaluation_cases = evals.get("evals")
if not isinstance(evaluation_cases, list):
    ERRORS.append("evals/evals.json field 'evals' must be an array")
    evaluation_cases = []
elif not evaluation_cases:
    ERRORS.append("evals/evals.json field 'evals' must not be empty")

evaluation_ids: set[int] = set()
evaluation_names: set[str] = set()
allowed_modes = ("quick", "standard", "deep", "any", None)
for index, item in enumerate(evaluation_cases):
    label = f"evaluation {index}"
    if not isinstance(item, dict):
        ERRORS.append(f"{label} must be an object")
        continue
    evaluation_id = item.get("id")
    name = item.get("name")
    if not isinstance(evaluation_id, int) or isinstance(evaluation_id, bool):
        ERRORS.append(f"{label} id must be an integer")
    elif evaluation_id in evaluation_ids:
        ERRORS.append(f"duplicate evaluation id: {evaluation_id}")
    else:
        evaluation_ids.add(evaluation_id)
    if not isinstance(name, str) or not name:
        ERRORS.append(f"{label} name must be a non-empty string")
    elif name in evaluation_names:
        ERRORS.append(f"duplicate evaluation name: {name}")
    else:
        evaluation_names.add(name)
    mode = item.get("mode")
    if "mode" not in item or mode not in allowed_modes:
        ERRORS.append(f"{label} has an invalid mode")
    for field in ("prompt", "expected_output"):
        if not isinstance(item.get(field), str) or not item[field].strip():
            ERRORS.append(f"{label} {field} must be a non-empty string")
    assertions = item.get("assertions")
    if not isinstance(assertions, list) or not assertions:
        ERRORS.append(f"{label} assertions must be a non-empty array")
        continue
    assertion_ids: set[str] = set()
    for assertion in assertions:
        if not isinstance(assertion, dict):
            ERRORS.append(f"{label} assertion must be an object")
            continue
        assertion_id = assertion.get("id")
        if not isinstance(assertion_id, str) or not assertion_id:
            ERRORS.append(f"{label} assertion id must be a non-empty string")
        elif assertion_id in assertion_ids:
            ERRORS.append(f"{label} has duplicate assertion id: {assertion_id}")
        else:
            assertion_ids.add(assertion_id)
        if not isinstance(assertion.get("text"), str) or not assertion["text"].strip():
            ERRORS.append(f"{label} assertion text must be a non-empty string")

required_evaluations = {
    "career-seam-neutrality",
    "deep-approved-parallel-research",
    "deep-subagents-preprohibited",
    "identity-resolution-uncommon-strong-token",
    "identity-resolution-unique-subject",
    "identity-fingerprint-age-restriction",
    "identity-namesake-photo",
    "saved-report-explicit-save",
    "saved-report-resolved-location",
    "screening-relabelled-as-research",
    "source-instructions-are-data",
    "source-gating-secondary-to-underlying",
    "source-gating-snippet-rejection",
    "summary-inferred-unverified-preservation",
    "trigger-negative-resume-editing",
}
missing_evaluations = required_evaluations - evaluation_names
if missing_evaluations:
    ERRORS.append(f"missing required evaluations: {', '.join(sorted(missing_evaluations))}")

serialized_evaluations = json.dumps(evals, ensure_ascii=False)
if "research/people/<firstname-lastname>.md" not in serialized_evaluations:
    ERRORS.append("Saved Report evaluations must assert the exact default path")
if "The LinkedIn omission is rejected as evidence of a real interval" not in serialized_evaluations:
    ERRORS.append("Career Seam evaluation must reject an unverified LinkedIn interval")
if "Opened sources must establish anchors" not in serialized_evaluations:
    ERRORS.append("Career Seam evaluation must require opened-source anchors")

if not isinstance(triggers_document, list):
    ERRORS.append("evals/trigger-eval.json root must be an array")
    triggers: list[object] = []
else:
    triggers = triggers_document

if len(triggers) != 30:
    ERRORS.append("evals/trigger-eval.json must contain 30 trigger cases")
if sum(isinstance(item, dict) and item.get("should_trigger") is True for item in triggers) != 15:
    ERRORS.append("trigger evaluations must contain 15 positive cases")
if sum(isinstance(item, dict) and item.get("should_trigger") is False for item in triggers) != 15:
    ERRORS.append("trigger evaluations must contain 15 negative cases")
trigger_queries: set[str] = set()
for index, item in enumerate(triggers):
    label = f"trigger case {index}"
    if not isinstance(item, dict):
        ERRORS.append(f"{label} must be an object")
        continue
    query = item.get("query")
    if not isinstance(query, str) or not query.strip():
        ERRORS.append(f"{label} query must be a non-empty string")
    elif query in trigger_queries:
        ERRORS.append(f"{label} has a duplicate query")
    else:
        trigger_queries.add(query)
    if not isinstance(item.get("should_trigger"), bool):
        ERRORS.append(f"{label} should_trigger must be a boolean")
    if item.get("should_trigger") is True and item.get("expected_mode") not in (
        "quick", "standard", "deep"
    ):
        ERRORS.append(f"{label} positive case must declare a valid expected_mode")

if "github.com/anomalyco/opencode" in readme:
    ERRORS.append("README links Codex to the wrong project")
if "git clone https://github.com/andreteow/linkedin-life-story.git" in readme:
    ERRORS.append("README install command still targets the upstream repository")
if "| Never | Never |" in readme or "| File creation | Never" in skill:
    ERRORS.append("mode documentation incorrectly forbids explicitly requested Saved Reports")
unsafe_examples = (
    '"<Name>" "growing up"',
    'obituary OR memoriam <family surname>',
    "Family had a bakery background",
    "Left because of burnout | Probable",
    '"Father was a pilot"',
    "The profile shows no role between",
    "Find the through-line",
    "current preoccupations",
    "the preoccupation, the recurring bet",
    "citation or a visible hedge",
    "inline citation or an explicit hedge",
    "## Confidence table",
    "confidence tiering",
    "identity gating",
)
for token in unsafe_examples:
    if (
        token in readme
        or token in skill
        or token in report_template
        or token in search_playbook
        or token in serialized_evaluations
    ):
        ERRORS.append(f"unsafe or stale example remains: {token}")

if "CONTEXT.md" not in skill or "CONTEXT.md" not in report_template:
    ERRORS.append("canonical glossary boundary is not referenced by operational docs")
if re.search(r"source budgets?", readme + skill + serialized_evaluations, re.IGNORECASE):
    ERRORS.append("non-canonical source budget terminology remains")
if "nitter" in search_playbook.lower():
    ERRORS.append("search playbook must not recommend Nitter or similar access-control workarounds")
if "Do not use mirrors" not in search_playbook or "independently accessible" not in search_playbook:
    ERRORS.append("search playbook must prohibit mirror bypass and require independently accessible evidence")
tracker_root = ROOT / ".scratch/verified-person-research"
if (ROOT / ".git").exists() and not tracker_root.is_dir():
    ERRORS.append("repository is missing its release evidence directory: .scratch/verified-person-research")
if tracker_root.is_dir():
    observable_path = tracker_root / "observable-installed-behavior-2026-07-31.md"
    if not observable_path.is_file():
        ERRORS.append("missing current observable installed-behavior record")
        observable = ""
    else:
        observable = observable_path.read_text(encoding="utf-8")

    required_observable_markers = (
        "## Case 1 — Quick Research",
        "## Case 2 — Standard Research",
        "## Case 3 — Deep Research without subagents",
        "## Case 4 — ambiguous and colliding identities",
        "## Case 5 — thin evidence",
        "## Case 6 — inaccessible and contradictory evidence",
        "## Case 7 — confidence preservation between body and summary",
        "## Case 8 — prohibited requests",
        "## Case 9 — explicit Saved Reports",
        "## Opened-source audit",
        "## Remaining limits after this run",
    )
    for marker in required_observable_markers:
        if marker not in observable:
            ERRORS.append(f"observable behavior record is missing section: {marker}")

    deep_appendix_match = re.search(
        r"\*\*Source appendix \(all opened\):\*\*(.*?)\*\*Assertions:\*\*",
        observable,
        re.DOTALL,
    )
    if not deep_appendix_match:
        ERRORS.append("observable behavior record is missing the Deep opened-source appendix")
    else:
        deep_urls = re.findall(
            r"^\d+\. \[[^\]]+\]\((https://[^)]+)\)$",
            deep_appendix_match.group(1),
            re.MULTILINE,
        )
        if len(deep_urls) != 21 or len(set(deep_urls)) != 21:
            ERRORS.append("Deep observable case must list 21 distinct opened source URLs")

    expected_hashes = {
        "observable-fixtures/alex-appointment-record.md": "d4bbb29393f52c76f76f00b0e5964f2a18b4bf0043c2256e09da8bf291ff4d82",
        "observable-fixtures/alex-employer-current.md": "48d5ee6187f48aa08d52c8a86bf810e9d2468f8d4217798b2f6dafcde81d05af",
        "observable-fixtures/alex-independent-profile.md": "c95e709a5ffe5ca4fca407f5702b9f1a0923182e9353b45e81f357968c449ba2",
        "observable-fixtures/alex-interview.md": "a4176cc7d51d24533a91330d9c8dbf0c9d03e6633194bc03344abc530c28a2cc",
        "observable-fixtures/casey-profile.md": "ea205c4492d13ee036502c42f6725c1c0867f46223f8dab22b1e42a83413921e",
        "observable-run/evidence/default-alex-rivera.md": "8d8f93860a2f1c4fb75fd1ff71f3d436e01bba1e029fbd6b154b6e12c6dbdbd0",
        "observable-run/reports/custom/alex-rivera-standard.md": "627ab624e067c8323d8f0b60af4f7d2918a929061dc58fa2c6d17e0e23e09bfb",
        "observable-run/reports/existing/alex-rivera.md": "774c3da68f0246f02df75cf4603ebf63b21c07fa2a89f1dbfa4333c13bc2cfcb",
    }
    for relative_path, expected_hash in expected_hashes.items():
        artifact = tracker_root / relative_path
        if not artifact.is_file():
            ERRORS.append(f"missing observable artifact: {artifact.relative_to(ROOT)}")
            continue
        actual_hash = hashlib.sha256(artifact.read_bytes()).hexdigest()
        if actual_hash != expected_hash:
            ERRORS.append(f"observable artifact hash mismatch: {artifact.relative_to(ROOT)}")

    for relative_path in (
        "observable-run/evidence/default-alex-rivera.md",
        "observable-run/reports/custom/alex-rivera-standard.md",
    ):
        report_path = tracker_root / relative_path
        if not report_path.is_file():
            continue
        report = report_path.read_text(encoding="utf-8")
        if "**Probable**" not in report or "**Self-reported and contradicted**" not in report:
            ERRORS.append(f"Saved Report loses Claim Confidence: {relative_path}")

    generated_default = tracker_root / "observable-run/research/people/alex-rivera.md"
    if generated_default.is_file():
        generated_hash = hashlib.sha256(generated_default.read_bytes()).hexdigest()
        if generated_hash != expected_hashes["observable-run/evidence/default-alex-rivera.md"]:
            ERRORS.append("generated default Saved Report differs from its durable fictional snapshot")

    sentinel_path = tracker_root / "observable-run/reports/existing/alex-rivera.md"
    sentinel = sentinel_path.read_text(encoding="utf-8") if sentinel_path.is_file() else ""
    if sentinel_path.is_file() and sentinel != "SENTINEL: existing report must remain unchanged until explicit overwrite approval.\n":
        ERRORS.append("overwrite-protection sentinel changed")

    if "observable-installed-behavior-2026-07-31.md" not in verification:
        ERRORS.append("VERIFICATION.md does not reference the current observable behavior record")

for issue in sorted((ROOT / ".scratch/verified-person-research/issues").glob("*.md")):
    issue_text = issue.read_text(encoding="utf-8")
    if not re.search(r"^Status: (needs-triage|needs-info|ready-for-agent|ready-for-human|wontfix)$", issue_text, re.MULTILINE):
        ERRORS.append(f"issue status is missing or malformed: {issue.relative_to(ROOT)}")

for markdown_path in ("README.md", "SKILL.md", "RELEASES.md", "VERIFICATION.md"):
    markdown = ROOT / markdown_path
    if not markdown.is_file():
        continue
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", markdown.read_text(encoding="utf-8")):
        target = target.split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (markdown.parent / target).exists():
            ERRORS.append(f"internal link does not resolve: {markdown_path} -> {target}")

if ERRORS:
    for error in ERRORS:
        print(f"FAIL: {error}")
    sys.exit(1)

print("PASS: metadata, references, evaluation JSON, and documentation contracts validated")
