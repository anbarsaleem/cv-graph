# CV Knowledge Graph

A structured knowledge graph of my professional experience — skills, projects, roles, and education — stored as an interconnected Obsidian vault.

**[View the interactive graph →](https://anbarsaleem.com/#cv-graph)**

## What is this?

Instead of a flat resume, this repo represents my career as a network of connected nodes. Each skill links to the projects that use it, each project links to the role where it was built, and every connection tells a story about how my experience fits together.

The graph is visualized as an interactive force-directed network on [my personal site](https://anbarsaleem.com), automatically updated every time I push changes here.

## Structure

```
cv-graph/
├── skills/       ← 50 technical skills with proficiency levels
├── projects/     ← 16 projects with metrics and resume bullets
├── roles/        ← 9 professional roles with responsibilities
├── education/    ← 2 degrees
├── templates/    ← Templates for adding new entries
├── scripts/      ← Graph data generator
├── graph.json    ← Auto-generated graph data for visualization
├── index.md      ← Full content catalog
└── SCHEMA.md     ← Frontmatter conventions
```

## How it works

Every page is a Markdown file with YAML frontmatter and `[[wikilinks]]` to related pages:

- **Skills** track proficiency level and link to projects/roles that use them
- **Projects** contain resume bullets, quantitative metrics, and skill links
- **Roles** list company, dates, responsibilities, and project links
- **Education** tracks degrees and status

A [GitHub Action](.github/workflows/generate-graph.yml) parses all pages on push, extracts the link graph, and generates `graph.json` — which powers the [interactive visualization](https://anbarsaleem.com/#cv-graph) on my site.

## Viewing locally

Open this folder in [Obsidian](https://obsidian.md) for the full graph view, backlinks, and search.

## Adding entries

```bash
# New skill
cp templates/new-skill.md skills/your-skill.md

# New project
cp templates/new-project.md projects/your-project.md
```

Fill in the frontmatter, add `[[wikilinks]]` to related pages, and update `index.md`.
