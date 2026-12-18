#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="496"
SKILL_SLUG="pro-career-pivot-skill-bridge"
REPO_URL="https://github.com/vbc-official/pro-career-pivot-skill-bridge.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Current Role & Industry" "Years of experience, core responsibilities, and strongest domain knowledge."
  printf '  - %s: %s\n' "Target Role & Industry" "Desired next role(s) and why it appeals (autonomy, pay, impact, lifestyle)."
  printf '  - %s: %s\n' "Constraints & Runway" "Financial runway, acceptable pay band during transition, and weekly upskilling hours."
  printf '  - %s: %s\n' "Existing Assets" "Current employer flexibility (internal transfer option), network ties, and existing technical/soft skills."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Transferable Skills & Gap Analysis matrix."
  printf '%s\n' "2. [ ] 1-2 scoped Bridge Project briefs with deliverables."
  printf '%s\n' "3. [ ] 60-second Pivot Narrative ('Why Now & Why Me') script."
  printf '%s\n' "4. [ ] 90-day phased transition roadmap (Validation -> Build -> Outreach)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
