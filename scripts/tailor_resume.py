#!/usr/bin/env python3
"""
Resume Tailoring Script
========================
Queries the CV Knowledge Graph vault and generates tailored resume bullet
points based on a job description.

Usage:
    python3 tailor_resume.py --job "job description text"
    python3 tailor_resume.py --job-file "job-description.txt"
    python3 tailor_resume.py --skills "python, docker, kubernetes"
    python3 tailor_resume.py --query "infrastructure automation"

Output: Tailored resume bullets written to queries/tailored-YYYY-MM-DD.md
"""

import argparse
import glob
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

VAULT = Path(__file__).parent.parent

def extract_yaml_frontmatter(filepath):
    """Extract YAML frontmatter from a markdown file."""
    with open(filepath) as f:
        content = f.read()
    if not content.startswith('---'):
        return {}, content
    parts = content.split('---', 2)
    if len(parts) < 3:
        return {}, content
    yaml_str = parts[1].strip()
    body = parts[2].strip()
    frontmatter = {}
    for line in yaml_str.split('\n'):
        if ':' in line:
            key, val = line.split(':', 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            # Parse lists
            if val.startswith('[') and val.endswith(']'):
                items = [i.strip().strip('"').strip("'") for i in val[1:-1].split(',')]
                frontmatter[key] = items
            else:
                frontmatter[key] = val
    return frontmatter, body

def load_all_pages(directory):
    """Load all markdown pages from a directory with their frontmatter."""
    pages = []
    for fpath in glob.glob(os.path.join(directory, '*.md')):
        fm, body = extract_yaml_frontmatter(fpath)
        fm['_path'] = fpath
        fm['_body'] = body
        fm['_file'] = os.path.basename(fpath)
        pages.append(fm)
    return pages

def extract_skills_from_text(text):
    """Extract potential skill keywords from a job description."""
    # Common tech keywords to look for
    skill_keywords = [
        'python', 'go', 'golang', 'java', 'javascript', 'typescript', 'c++', 'c#',
        'docker', 'kubernetes', 'k8s', 'aws', 'azure', 'gcp', 'cloud',
        'terraform', 'ansible', 'puppet', 'chef', 'ci/cd', 'devops', 'iac',
        'react', 'vue', 'angular', 'node', 'node.js', 'express', 'flask', 'django',
        'fastapi', 'rest', 'graphql', 'grpc', 'api',
        'sql', 'nosql', 'mongodb', 'postgres', 'mysql', 'redis', 'dynamodb', 'couchbase',
        'linux', 'unix', 'bash', 'shell',
        'prometheus', 'grafana', 'datadog', 'observability', 'monitoring',
        'git', 'github', 'gitlab', 'bitbucket',
        'microservices', 'serverless', 'lambda', 'containers',
        'vpn', 'tls', 'ssl', 'security', 'authentication', 'authorization',
        'agile', 'scrum', 'kanban',
        'ml', 'ai', 'rag', 'llm', 'nlp', 'generative ai', 'machine learning',
        'streamlit', 'fastapi', 'tailwind', 'css', 'html',
        'tailscale', 'strongswan', 'ikev2', 'mdm', 'libvirt',
        'unity', 'c#', 'vr', 'ar',
    ]
    found = []
    text_lower = text.lower()
    for skill in skill_keywords:
        if skill in text_lower:
            found.append(skill)
    return found

def extract_metrics(text):
    """Extract numerical metrics from text."""
    metrics = []
    # Numbers with percentages
    for m in re.finditer(r'(\d+)%', text):
        metrics.append(m.group(0))
    # Numbers with +
    for m in re.finditer(r'(\d+)\+', text):
        metrics.append(m.group(0))
    # Time reductions
    for m in re.finditer(r'(\d+\s*(?:hours?|minutes?|days?|weeks?|months?))', text, re.I):
        metrics.append(m.group(0))
    return metrics

def score_project(project, job_skills, job_text):
    """Score a project against job requirements."""
    score = 0
    skills_used = project.get('skills', [])
    if isinstance(skills_used, str):
        # Parse wikilinks
        skills_used = [s.strip('[]') for s in re.findall(r'\[\[(.+?)\]\]', skills_used)]
    
    # Skill match score
    for skill in skills_used:
        skill_lower = skill.lower()
        for job_skill in job_skills:
            if job_skill in skill_lower or skill_lower in job_skill:
                score += 3
    
    # Check bullet points for keyword matches
    body = project.get('_body', '')
    for word in job_skills:
        if word.lower() in body.lower():
            score += 1
    
    # Has metrics? Bonus
    if extract_metrics(body):
        score += 2
    
    return score

def generate_tailored_resume(job_description, job_title=None):
    """Generate tailored resume content."""
    job_skills = extract_skills_from_text(job_description)
    
    # Load all projects
    projects = load_all_pages(VAULT / 'projects')
    roles = load_all_pages(VAULT / 'roles')
    skills = load_all_pages(VAULT / 'skills')
    education = load_all_pages(VAULT / 'education')
    
    # Score and rank projects
    scored = []
    for p in projects:
        s = score_project(p, job_skills, job_description)
        if s > 0:
            scored.append((s, p))
    scored.sort(key=lambda x: x[0], reverse=True)
    
    # Build output
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    output = f"# Tailored Resume — {job_title or 'Custom'}\n"
    output += f"\n> Generated: {now}\n"
    output += f"> Target: {job_title or 'Position'}\n"
    output += f"> Matched skills from job: {', '.join(job_skills[:15])}\n\n"
    
    # Summary
    output += "## Summary\n"
    output += "Software Engineer focused on infrastructure automation,\n"
    output += "observability, and internal tooling. Proven track record of reducing operational\n"
    output += "overhead by 70%+ through automation and building tools that manage 300+ production systems.\n\n"
    
    # Ranked projects with bullets
    output += "## Relevant Experience\n\n"
    for score, proj in scored[:6]:  # Top 6
        title = proj.get('title', 'Unknown')
        output += f"### {title}\n"
        output += f"**Match Score:** {score}\n\n"
        
        # Extract bullets from body
        body = proj.get('_body', '')
        bullets_section = re.search(r'## Resume Bullets\n(.*?)(?:\n##|\Z)', body, re.DOTALL)
        if bullets_section:
            for line in bullets_section.group(1).strip().split('\n'):
                line = line.strip()
                if line.startswith('-'):
                    output += f"{line}\n"
            output += "\n"
        
        # Skills used
        skills_used = proj.get('skills', [])
        if isinstance(skills_used, str):
            skills_used = [s.strip('[]') for s in re.findall(r'\[\[(.+?)\]\]', skills_used)]
        output += f"**Skills:** {', '.join(skills_used)}\n\n"
        output += "---\n\n"
    
    # Technical skills summary
    output += "## Technical Skills\n\n"
    output += "**Languages:** Python, Go, TypeScript, C, C++, Bash, SQL (PostgreSQL)\n"
    output += "**Infrastructure & IaC:** Terraform, Ansible (Vault, Playbooks), Packer, Docker, Kubernetes, LXC/KVM, GitHub Actions, Azure DevOps CI/CD\n"
    output += "**Cloud:** AWS (Lightsail, DynamoDB, Outposts, AMI), GCP, Azure DevOps\n"
    output += "**Observability:** Prometheus, Grafana, Node Exporter, custom dashboards, alerting rules\n"
    output += "**Networking:** Cloudflare Tunnels, Tailscale, SSH hardening, strongSwan/IKEv2, certificate management\n"
    output += "**AI/ML:** LLM APIs (OpenAI, Anthropic), RAG pipelines, structured outputs, GGUF model serving\n"
    output += "**Backend/Data:** PostgreSQL, DynamoDB, FastAPI, REST APIs, .NET REST API, Couchbase\n"
    output += "**Systems:** gRPC, Protobuf, concurrency primitives, socket programming, libvirt\n\n"
    
    # Education
    output += "## Education\n\n"
    for edu in education:
        title = edu.get('title', '')
        status = edu.get('status', '')
        output += f"- **{title}** ({status})\n"
    
    return output

def main():
    parser = argparse.ArgumentParser(description='Tailor resume from CV Knowledge Graph')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--job', type=str, help='Job description text')
    group.add_argument('--job-file', type=str, help='Path to job description file')
    group.add_argument('--skills', type=str, help='Comma-separated skills to match')
    group.add_argument('--query', type=str, help='Free-text query to search vault')
    parser.add_argument('--title', type=str, help='Job title for output')
    
    args = parser.parse_args()
    
    if args.job:
        desc = args.job
    elif args.job_file:
        with open(args.job_file) as f:
            desc = f.read()
    elif args.skills:
        desc = f"Required skills: {args.skills}"
    elif args.query:
        desc = args.query
    
    result = generate_tailored_resume(desc, args.title)
    
    # Save to queries directory
    os.makedirs(VAULT / 'queries', exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M")
    outpath = VAULT / 'queries' / f'tailored-{timestamp}.md'
    with open(outpath, 'w') as f:
        f.write(result)
    
    print(result)
    print(f"\n✓ Saved to {outpath}")

if __name__ == '__main__':
    main()
