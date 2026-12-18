#!/usr/bin/env python3
"""Python runner and input validator for pro-career-pivot-skill-bridge."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "496",
  "slug": "pro-career-pivot-skill-bridge",
  "title": "Mapping Transferable Skills for a Structured Career Pivot",
  "description": "Designs a low-risk, structured career pivot plan that maps transferable skills from a current domain to a target role, closes high-ROI skill gaps, and builds bridge credibility.",
  "category": "Career, Productivity & Creator",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Current Role & Industry",
      "detail": "Years of experience, core responsibilities, and strongest domain knowledge."
    },
    {
      "field": "Target Role & Industry",
      "detail": "Desired next role(s) and why it appeals (autonomy, pay, impact, lifestyle)."
    },
    {
      "field": "Constraints & Runway",
      "detail": "Financial runway, acceptable pay band during transition, and weekly upskilling hours."
    },
    {
      "field": "Existing Assets",
      "detail": "Current employer flexibility (internal transfer option), network ties, and existing technical/soft skills."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Run the Two-Axis Pivot & Bridge Assessment",
      "actions": [
        "Compare Current vs. Target across Role Function and Industry; identify intermediate 'bridge roles' if both axes differ.",
        "Check internal-transfer opportunities at the current company as the lowest-friction bridge."
      ]
    },
    {
      "stepTitle": "Build the Transferable Skill & Gap Matrix",
      "actions": [
        "Analyze 5-8 real job postings for the target role to extract must-have skills and terminology.",
        "Map current skills into: Direct Matches (rebrand terminology), Partial Matches (light upskilling), and True Gaps (prioritize top 2-3)."
      ]
    },
    {
      "stepTitle": "Design 1-2 High-Signal Bridge Projects",
      "actions": [
        "Scope a realistic portfolio project, volunteer consulting gig, or internal cross-functional initiative that proves competence in the target role.",
        "Document the project publicly as a crisp case study."
      ]
    },
    {
      "stepTitle": "Craft the Pivot Narrative ('Why Now & Why Me')",
      "actions": [
        "Write a 60-second pitch connecting past domain mastery to the target role so recruiters see a logical arc, not random wandering.",
        "Align LinkedIn headline, About section, and resume summary around the same unified bridge story."
      ]
    },
    {
      "stepTitle": "Execute a 90-Day Validation & Warm Outreach Sprint",
      "actions": [
        "Complete 5 informational chats with people who made a similar pivot, refine the resume/LinkedIn, and target warm referrals.",
        "Track weekly outreach, skill-building hours, and interview conversion rates in a simple 90-day sprint log."
      ]
    }
  ],
  "rules": [
    "One-Axis Rule: Keep either Industry constant (e.g., Healthcare Ops -> Healthcare PM) or Function constant (e.g., SaaS Sales -> FinTech Sales) whenever possible.",
    "80/20 Gap Rule: Only study the 2-3 core skills appearing in >=70% of target job postings.",
    "Pitch Formula: 'Over [X years] in [Old Role], I mastered [Transferable Strengths]. Doing [Bridge Project] showed me how to apply that to [Target Role] to drive [Outcome].'"
  ],
  "pitfalls": [
    "Enrolling in an expensive 6-month program before talking to a single person actually working in the target role.",
    "Using old-industry acronyms on the new resume that confuse target hiring managers.",
    "Applying cold to 200 online postings with a non-standard background instead of leveraging warm intros.",
    "Undervaluing soft/domain skills (stakeholder management, compliance, customer empathy) that junior natives lack."
  ],
  "checklist": [
    "Transferable Skills & Gap Analysis matrix.",
    "1-2 scoped Bridge Project briefs with deliverables.",
    "60-second Pivot Narrative ('Why Now & Why Me') script.",
    "90-day phased transition roadmap (Validation -> Build -> Outreach)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
