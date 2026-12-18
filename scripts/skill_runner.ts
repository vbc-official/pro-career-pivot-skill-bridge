import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
