---
title: CV Knowledge Graph Schema
created: 2026-06-28
updated: 2026-06-28
---

# Wiki Schema

## Domain
Personal CV knowledge graph — skills, projects, roles, education, and metrics.
Used as a source of truth for resume tailoring and job applications.

## Conventions
- File names: lowercase, hyphens, no spaces (e.g., `python.md`, `infrastructure-validation.md`)
- Every page starts with YAML frontmatter
- Use `[[wikilinks]]` to link between pages (minimum 2 outbound links per page)
- Every new page must be added to `index.md`
- Every action appended to `log.md`
- **Provenance:** Original pages trace back to `raw/linkedin-resume-2026-06-28.md`; experience updates verified against `~/Desktop/Jobs/CLAUDE.md` (canonical source of truth)

## Frontmatter

Skills:
  ```yaml
  ---
  title: Skill Name
  created: YYYY-MM-DD
  updated: YYYY-MM-DD
  type: skill
  tags: [skill, category]
  proficiency: expert | advanced | intermediate | learning
  related: [[Related Skill 1]], [[Related Skill 2]]
  ---
  ```

Projects:
  ```yaml
  ---
  title: Project Name
  created: YYYY-MM-DD
  updated: YYYY-MM-DD
  type: project
  tags: [project, domain]
  role: [[Role Page]]
  skills: [[Skill 1]], [[Skill 2]], ...
  metrics: ["metric 1", "metric 2"]
  ---
  ```

Roles:
  ```yaml
  ---
  title: Role Title at Company
  created: YYYY-MM-DD
  updated: YYYY-MM-DD
  type: role
  tags: [role, company]
  company: Company Name
  dates: "Start - End"
  projects: [[Project 1]], [[Project 2]]
  skills_used: [[Skill 1]], [[Skill 2]]
  ---
  ```

## Tag Taxonomy
- **Type:** skill, project, role, education, metric
- **Skill categories:** language, framework, tool, platform, database, infrastructure, methodology
- **Project domains:** infrastructure, automation, ai-ml, web, mobile, devops, observability, security, vr
- **Companies:** parachute-health, att, artemis-ops, genmab, ups, colgate-palmolive, njit, njit-robotics-club, personal

## Page Thresholds
- Create a skill page for every technical skill used in 1+ projects
- Create a project page for every distinct project with measurable outcomes
- Create a role page for every employment position
- Split pages over 200 lines

## Update Policy
- New experience → add project page, update role page, link skills
- New skill learned → create skill page, link to projects that use it
- When updating, bump `updated` date
