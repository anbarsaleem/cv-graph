# Pointing Claude Code at the CV Knowledge Graph

## Current Setup (Recommended)

The actual resume tailoring workflow is defined in `~/Desktop/Jobs/CLAUDE.md`. It uses a multi-agent pipeline:

1. **Writer Agent** (Opus/Sonnet) — reads the cv-graph + job description, produces a tailored LaTeX resume
2. **Critic Agent** (Haiku) — evaluates the resume against the JD, returns PASS or REVISE
3. **Iteration** — up to 3 revision rounds until PASS

Claude Code reads this vault directly via file paths. No separate script needed.

### How it works

When Claude Code tailors a resume, it:
1. Reads `index.md` for the full page catalog
2. Reads `skills/` pages to find which projects and roles used each skill
3. Reads `projects/` pages for pre-written resume bullets and metrics
4. Reads `roles/` pages for company context and date ranges
5. Composes a tailored `.tex` file using the LaTeX template in `~/Desktop/Jobs/CLAUDE.md`

### Vault location

This vault lives at `~/Documents/cv-graph/` (synced via Syncthing from WSL origin at `/opt/data/cv-graph/`).

## Standalone Script (Basic Keyword Matching)

A simple Python script exists for quick skill matching without Claude Code:

```bash
python3 scripts/tailor_resume.py --job "job description text"
python3 scripts/tailor_resume.py --job-file "job-description.txt"
python3 scripts/tailor_resume.py --skills "python, docker, kubernetes"
```

Output goes to `queries/tailored-YYYYMMDD-HHMM.md`.

This script does basic keyword extraction and project scoring. It does NOT produce LaTeX output or run the Writer/Critic review loop. Use it for quick relevance checks, not final resumes.

## Updating the Vault

When you add new experience, follow `SCHEMA.md` conventions:
1. Create project page in `projects/`
2. Update relevant skill pages with backlinks
3. Update the role page
4. Add to `index.md`
5. Append to `log.md`

Claude Code picks up changes automatically on the next run.

## Vault Stats

- 50 skill pages
- 16 project pages
- 9 role pages
- 2 education pages
- 77 total pages
