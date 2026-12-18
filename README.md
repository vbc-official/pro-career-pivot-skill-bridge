# Mapping Transferable Skills for a Structured Career Pivot (Lập bản đồ kỹ năng chuyển giao cho lộ trình chuyển ngành bài bản)

> **Category / Danh mục:** Career, Productivity & Creator | **Repository:** `vbc-official/pro-career-pivot-skill-bridge` | **License:** MIT

- **EN:** Designs a low-risk, structured career pivot plan that maps transferable skills from a current domain to a target role, closes high-ROI skill gaps, and builds bridge credibility.
- **VI:** **Lập bản đồ kỹ năng chuyển giao cho lộ trình chuyển ngành bài bản** - Thiết kế kế hoạch chuyển hướng nghề nghiệp ít rủi ro bằng cách ánh xạ kỹ năng chuyển giao từ lĩnh vực hiện tại sang vai trò mới, lấp khoảng trống kỹ năng ROI cao và xây dựng uy tín cầu nối.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Mapping Transferable Skills for a Structured Career Pivot** (**Lập bản đồ kỹ năng chuyển giao cho lộ trình chuyển ngành bài bản**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Transitioning between adjacent or new career tracks (e.g., Engineer to PM, Teacher to UX/L&D, Finance to Data Analytics).
- Evaluating whether a pivot requires a full degree/bootcamp or can be bridged via targeted portfolio projects.
- Translating domain-specific jargon into the exact vocabulary of the target industry.
- Testing a target career via low-cost experiments before resigning.

**Sample Prompts (EN / VI):**
- *"Use `pro-career-pivot-skill-bridge` to execute Mapping Transferable Skills for a Structured Career Pivot for my current project."*
- *"Áp dụng skill `pro-career-pivot-skill-bridge` (Lập bản đồ kỹ năng chuyển giao cho lộ trình chuyển ngành bài bản) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Mapping Transferable Skills for a Structured Career Pivot."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Pivot Along One Axis First: Changing industry OR role is much safer and faster than changing both simultaneously.
- Proof Beats Credentials: One real-world capstone project or internal transfer beats three generic online certificates.
- Translate, Don't Erase: Reframe past experience as an unfair advantage in the new domain rather than starting from zero.
- Test Before Leaping: Validate day-to-day reality via 5+ informational interviews and a weekend micro-project.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Current Role & Industry** | Years of experience, core responsibilities, and strongest domain knowledge. |
| **Target Role & Industry** | Desired next role(s) and why it appeals (autonomy, pay, impact, lifestyle). |
| **Constraints & Runway** | Financial runway, acceptable pay band during transition, and weekly upskilling hours. |
| **Existing Assets** | Current employer flexibility (internal transfer option), network ties, and existing technical/soft skills. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Current Role & Industry": "<Years of experience, core responsibilities, and >",
  "Target Role & Industry": "<Desired next role(s) and why it appeals (autonom>",
  "Constraints & Runway": "<Financial runway, acceptable pay band during tra>",
  "Existing Assets": "<Current employer flexibility (internal transfer >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Run the Two-Axis Pivot & Bridge Assessment
  - Compare Current vs. Target across Role Function and Industry; identify intermediate 'bridge roles' if both axes differ.
  - Check internal-transfer opportunities at the current company as the lowest-friction bridge.

### Step 2: Build the Transferable Skill & Gap Matrix
  - Analyze 5-8 real job postings for the target role to extract must-have skills and terminology.
  - Map current skills into: Direct Matches (rebrand terminology), Partial Matches (light upskilling), and True Gaps (prioritize top 2-3).

### Step 3: Design 1-2 High-Signal Bridge Projects
  - Scope a realistic portfolio project, volunteer consulting gig, or internal cross-functional initiative that proves competence in the target role.
  - Document the project publicly as a crisp case study.

### Step 4: Craft the Pivot Narrative ('Why Now & Why Me')
  - Write a 60-second pitch connecting past domain mastery to the target role so recruiters see a logical arc, not random wandering.
  - Align LinkedIn headline, About section, and resume summary around the same unified bridge story.

### Step 5: Execute a 90-Day Validation & Warm Outreach Sprint
  - Complete 5 informational chats with people who made a similar pivot, refine the resume/LinkedIn, and target warm referrals.
  - Track weekly outreach, skill-building hours, and interview conversion rates in a simple 90-day sprint log.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- One-Axis Rule: Keep either Industry constant (e.g., Healthcare Ops -> Healthcare PM) or Function constant (e.g., SaaS Sales -> FinTech Sales) whenever possible.
- 80/20 Gap Rule: Only study the 2-3 core skills appearing in >=70% of target job postings.
- Pitch Formula: 'Over [X years] in [Old Role], I mastered [Transferable Strengths]. Doing [Bridge Project] showed me how to apply that to [Target Role] to drive [Outcome].'

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Enrolling in an expensive 6-month program before talking to a single person actually working in the target role.
- [!] Using old-industry acronyms on the new resume that confuse target hiring managers.
- [!] Applying cold to 200 online postings with a non-standard background instead of leveraging warm intros.
- [!] Undervaluing soft/domain skills (stakeholder management, compliance, customer empathy) that junior natives lack.

### Verification Checklist
- [ ] Transferable Skills & Gap Analysis matrix.
- [ ] 1-2 scoped Bridge Project briefs with deliverables.
- [ ] 60-second Pivot Narrative ('Why Now & Why Me') script.
- [ ] 90-day phased transition roadmap (Validation -> Build -> Outreach).

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pro-career-pivot-skill-bridge.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pro-career-pivot-skill-bridge` (Windows) or `~/.gemini/config/plugins/pro-career-pivot-skill-bridge` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pro-career-pivot-skill-bridge/` into `.agents/skills/pro-career-pivot-skill-bridge` or `.claude/skills/pro-career-pivot-skill-bridge`.

### Repository Layout / Cấu trúc tệp
```text
pro-career-pivot-skill-bridge/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pro-career-pivot-skill-bridge/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
