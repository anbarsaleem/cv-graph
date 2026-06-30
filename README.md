# CV Knowledge Graph

> Personal knowledge graph for resume tailoring. 77 pages.

## Quick Start

### Viewing
Open this folder in **Obsidian** for the full graph view experience:
- **Graph View** → See all skills, projects, and roles as a visual network
- **Backlinks** → Click any skill to see which projects use it
- **Search** → Full-text search across all pages

### Updating Your Vault

**When you complete a new project:**
1. Copy `templates/new-project.md` to `projects/your-project.md`
2. Fill in the frontmatter (skills, metrics, role)
3. Update relevant skill pages to link back to this project
4. Add to `index.md` under Projects
5. Append to `log.md`

**When you learn a new skill:**
1. Copy `templates/new-skill.md` to `skills/your-skill.md`
2. Fill in proficiency and related skills
3. Link from any projects that use it
4. Add to `index.md` under Skills

**When you start a new role:**
1. Create a new page in `roles/` 
2. Link to projects done at that role
3. List skills used

### Resume Tailoring

The primary tailoring workflow is the multi-agent pipeline in `~/Desktop/Jobs/CLAUDE.md` (Writer→Critic agents via Claude Code). See `queries/claude-code-guide.md` for details.

For quick keyword matching without Claude Code:
```bash
python3 scripts/tailor_resume.py --job "job-description.txt"
```

## Structure

```
cv-graph/
├── skills/       ← 50 skill pages
├── projects/     ← 16 project pages  
├── roles/        ← 9 role pages
├── education/    ← 2 education pages
├── templates/    ← New page templates
├── scripts/      ← Tailoring script
├── raw/          ← Source material
├── queries/      ← Tailoring results & guides
├── index.md      ← Content catalog
├── log.md        ← Action log
└── SCHEMA.md     ← Conventions & taxonomy
```

## Sync

This vault is synced via Syncthing across devices. See `queries/syncthing-setup.md` for setup on your other devices.

## Status

- [x] Vault created (77 pages)
- [x] Syncthing configured on WSL
- [x] Claude Code integration documented
- [x] Experience updates applied (2026-06-30): hackathon, Packer/AMI, GPU inference, OMSCS courses
- [ ] Syncthing installed on Mac (TODO: `brew install syncthing`)
- [ ] Syncthing installed on iPhone (TODO: Install Syncthing-Fork from App Store)
- [ ] Devices paired and syncing
