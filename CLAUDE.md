# CV Knowledge Graph

This directory is a resume/CV knowledge graph for Anbar Saleem. It contains structured professional data used for resume tailoring and job applications.

## Structure

- `skills/` — Technical skills with proficiency levels and project backlinks
- `projects/` — Projects with metrics, resume bullets, and skill links
- `roles/` — Employment history with company, dates, projects, and skills
- `education/` — Degrees and academic background
- `templates/` — Templates for adding new skills/projects
- `SCHEMA.md` — Frontmatter schema and conventions
- `index.md` — Full catalog of all pages
- `log.md` — Chronological change log

## How to use this graph for resume tailoring

When the user asks to tailor a resume for a job posting:

1. Read the job description and extract required skills, technologies, and responsibilities
2. Read `index.md` for the full page catalog
3. Read `SCHEMA.md` for the data model
4. For each required skill, read the matching file in `skills/` to find which projects and roles used it
5. Read the relevant `projects/` files to get pre-written resume bullets and quantitative metrics
6. Read the relevant `roles/` files for company context and date ranges
7. Compose a tailored resume that emphasizes the most relevant experience, reusing the pre-written bullets and adapting them to match the job description's language

## Key conventions

- All links use Obsidian `[[wikilinks]]` syntax
- Every skill file lists projects and roles in its "Used In" section
- Every project file has a "Resume Bullets" section with ready-to-use bullet points
- Every project file has a "Metrics" section with quantitative achievements
- Proficiency levels: expert, advanced, intermediate, learning

## Quick skill lookup

To find all projects using a skill: read `skills/<skill-name>.md` → "Used In" section.
To find all skills for a role: read `roles/<role-name>.md` → `skills_used` frontmatter.
To get resume bullets: read `projects/<project-name>.md` → "Resume Bullets" section.
