# CV Knowledge Graph Log

> Chronological record of all vault actions. Append-only.
> Format: `## [YYYY-MM-DD] action | subject`

## [2026-06-28] create | CV Knowledge Graph initialized
- Source: LinkedIn profile (linkedin.com/in/anbarsaleem)
- Skills extracted: 43
- Projects extracted: 11
- Roles extracted: 9
- Education pages: 2
- Total pages: 64
- Schema: /opt/data/cv-graph/SCHEMA.md

## [2026-06-29] fix | Data quality audit and repairs
- Removed duplicate skill pages: `reactjs.md` (merged into `react.md`), `rest.md` (merged into `rest-api.md`)
- Normalized all wikilinks: `[[React.js]]`/`[[REACT.JS]]` → `[[React]]`, `[[REST]]` → `[[REST API]]`
- Fixed AT&T role references: `[[Software Engineer At Tt]]` → `[[Software Engineer at AT&T]]`
- Fixed all project `role:` frontmatter and `Built during` context links to match canonical role titles
- Removed duplicate `[[React]]` entries in Artemis Ops role and SaaS Frontend Refactor project
- Populated `## Used In` backlinks in 36 skill files (was empty placeholder comments)
- Created missing `metrics/` directory
- Updated index.md: removed duplicate entries, updated page count (64 → 62)
- Graph is now fully bidirectional: projects→skills AND skills→projects

## [2026-06-30] audit | Claude Code guide fix + experience accuracy audit
- **Fixed hallucinations:**
  - `projects/ai-compliance-forms.md`: Replaced `[[Python]]` with `[[Typescript]]` in skills (agent was TypeScript per CLAUDE.md, not Python)
  - `roles/software-engineer-artemis-ops.md`: Removed `[[Python]]` from skills_used (no Python used at Artemis Ops per CLAUDE.md)
  - `roles/vex-team-programmer.md`: Changed company from "VEX Robotics" to "NJIT Robotics Club" (per CLAUDE.md)
- **Fixed Claude Code integration guide** (`queries/claude-code-guide.md`):
  - Replaced all `/opt/data/cv-graph/` WSL paths with correct Mac paths
  - Fixed "CLIDE.md" typo to "CLAUDE.md"
  - Documented the actual multi-agent Writer/Critic tailoring workflow from `~/Desktop/Jobs/CLAUDE.md`
  - Updated skill/page counts
- **Fixed README.md**: Updated page counts (64→78), skill counts (42→51), project counts (11→16), removed stale script path
- **Fixed tailor_resume.py**: Removed "3+ years" YoE claim, updated hardcoded Technical Skills to match actual inventory, removed Java, removed misleading "/100" score display
- **Fixed raw/linkedin-resume-2026-06-28.md**: Corrected YoE from "4"/"3" to "~2" with note about LinkedIn counting internships, updated CONFIG `yoe: 2`
- **Added missing project**: `projects/ai-course-mentor.md` (was in CLAUDE.md but had no cv-graph page)
- **Updated skill backlinks**: python, openai, streamlit, docker (for AI Course Mentor)
- Updated index.md: 16 projects, 78 total pages

## [2026-06-30] ingest | Experience updates and new projects
- **New project pages (4):**
  - `projects/packer-ami-pipeline.md` — Packer pipeline generating AMIs for AWS Outposts via GitHub Actions
  - `projects/redfish-api-server-profiler.md` — Bare-metal server profiling tool (Redfish API)
  - `projects/gpu-inference-server.md` — GPU inference server with GitHub repo link
  - `projects/concurrent-file-transfer.md` — GT OS course project (C, Go, C++, gRPC, Protobuf)
- **New skill pages (10):**
  - `skills/packer.md`, `skills/kubernetes.md`, `skills/terraform.md`, `skills/github-actions.md`
  - `skills/grpc.md`, `skills/protobuf.md`, `skills/bash.md`, `skills/cloudflare.md`
  - `skills/c-lang.md` (C language, distinct from C#), `skills/cpp.md` (C++)
- **Updated role pages:**
  - `roles/software-engineer-at-tt.md` — Added Packer AMI Pipeline, Redfish API Server Profiler projects; hackathon context to VPN; new skills (Packer, AWS, GitHub Actions, REST API)
  - `roles/personal-homelab.md` — Added GPU Inference Server project; expanded skills (Go, Terraform, Kubernetes, GitHub Actions, Cloudflare, Bash)
- **Updated project pages:**
  - `projects/zero-touch-vpn-provisioning.md` — Added hackathon achievement (top 3/100+, symposium presentation)
  - `projects/multi-node-homelab.md` — Expanded with Kubernetes, Terraform, GitHub Actions, Go; added detailed resume bullets
- **Updated education:**
  - `education/ms-computer-science-georgia-tech.md` — Added completed OMSCS coursework: Graduate OS, Intro to Info Security, GPU Hardware and Software
- **Updated skill backlinks (10):** go, cicd, iac, tailscale, linux, rest-api, aws, python, docker, ai, generative-ai
- **Updated index.md:** page count 62 → 76, added all new entries
- Total pages: 76

## How to Update This Log
When adding new content, append:
```
## [YYYY-MM-DD] ingest | New Project Name
- Added project page: projects/new-project.md
- Updated skills: [[Skill A]], [[Skill B]]
- Updated role: [[Role Page]]
- Updated index.md
```

## How to Add New Experience
1. Create a new project page in `projects/` using `templates/new-project.md`
2. Update relevant skill pages to link to the new project
3. Update the role page where this was done
4. Add entry to index.md under Projects
5. Append to this log
6. Update SCHEMA.md tag taxonomy if new categories needed

## [2026-12-03] ingest | Lead Automation Engineer at Parachute Health
- Added role page: roles/lead-automation-engineer-parachute-health.md
- Added projects: claude-apps-deployment-pipeline, security-agent-coverage-audit, okta-terraform-migration, n8n-automation-platform
- Added skills: [[Okta]], [[HashiCorp Vault]], [[n8n]]
- Updated skill backlinks: terraform, github-actions, aws, iac, cicd, python, generative-ai, observability
- Updated role: [[Software Engineer at AT&T]] dates Jul 2025 - Aug 2026
- Updated education: added Advanced Operating Systems (Fall 2026)
- Updated index.md and SCHEMA.md company tags
- Source: Anbar_Saleem_Resume_5.pdf (Dec 2026)
