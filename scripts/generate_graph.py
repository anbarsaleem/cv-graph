#!/usr/bin/env python3
"""
Parses the CV Knowledge Graph vault and generates graph.json
with nodes and edges for visualization.
"""

import json
import os
import re
from pathlib import Path

VAULT = Path(__file__).parent.parent

CONTENT_DIRS = ["skills", "projects", "roles", "education"]

SKIP_FILES = {
    "CLAUDE.md", "README.md", "SCHEMA.md", "index.md", "log.md",
}

LABEL_OVERRIDES = {
    "Ai": "AI", "Api": "API", "Aws": "AWS", "Cicd": "CI/CD",
    "Ci/cd": "CI/CD", "Cpp": "C++", "Devops": "DevOps", "Grpc": "gRPC",
    "Iac": "IaC", "Ikev2": "IKEv2", "Mdm": "MDM", "Ml": "ML",
    "Nosql": "NoSQL", "Openai": "OpenAI", "Rag": "RAG", "Sql": "SQL",
    "Vpn": "VPN", "Net": ".NET", "Dynamodb": "DynamoDB",
    "Generative Ai": "Generative AI", "Typescript": "TypeScript",
    "C#": "C#",
}

TYPE_LABEL_TO_EXPERIENCE = {
    "Full-time": "professional",
    "Contract": "professional",
    "Internship": "internship",
    "Internship + Research": "academic",
    "Part-time": "academic",
    "Extracurricular": "academic",
    "Personal Project": "personal",
}


def extract_frontmatter(filepath):
    with open(filepath) as f:
        content = f.read()
    if not content.startswith("---"):
        return {}, content
    parts = content.split("---", 2)
    if len(parts) < 3:
        return {}, content
    fm = {}
    for line in parts[1].strip().split("\n"):
        if ":" in line:
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if val.startswith("[") and val.endswith("]"):
                items = [i.strip().strip('"').strip("'") for i in val[1:-1].split(",")]
                fm[key] = items
            else:
                fm[key] = val
    return fm, parts[2]


def extract_wikilinks(text):
    return list(set(re.findall(r"\[\[(.+?)\]\]", text)))


def normalize_id(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def build_graph():
    nodes = {}
    edges = set()
    role_fm_by_id = {}
    project_role_links = {}

    for dirname in CONTENT_DIRS:
        dirpath = VAULT / dirname
        if not dirpath.exists():
            continue
        for fpath in sorted(dirpath.glob("*.md")):
            fm, body = extract_frontmatter(fpath)
            raw_title = fm.get("title", fpath.stem.replace("-", " ").title())
            title = LABEL_OVERRIDES.get(raw_title, raw_title)
            node_type = fm.get("type", dirname)
            node_id = normalize_id(title)

            node = {
                "id": node_id,
                "label": title,
                "type": node_type,
                "file": f"{dirname}/{fpath.name}",
            }

            if node_type == "skill":
                node["proficiency"] = fm.get("proficiency", "intermediate")
                tags = fm.get("tags", [])
                if isinstance(tags, list) and len(tags) > 1:
                    node["category"] = tags[1]
            elif node_type == "role":
                node["company"] = fm.get("company", "")
                node["dates"] = fm.get("dates", "")
                type_label = fm.get("type_label", "")
                node["experience"] = TYPE_LABEL_TO_EXPERIENCE.get(type_label, "professional")
                role_fm_by_id[node_id] = fm
            elif node_type == "project":
                metrics = fm.get("metrics", [])
                if isinstance(metrics, list):
                    node["metrics"] = metrics
                role_ref = fm.get("role", "")
                if isinstance(role_ref, list):
                    role_ref = " ".join(role_ref)
                role_links = extract_wikilinks(role_ref) if "[[" in role_ref else [role_ref]
                project_role_links[node_id] = role_links
            elif node_type == "education":
                node["status"] = fm.get("status", "")
                node["experience"] = "academic"

            nodes[node_id] = node

            full_text = (body or "") + "\n"
            for key in ["skills", "projects", "related", "role", "skills_used"]:
                val = fm.get(key, "")
                if isinstance(val, list):
                    full_text += " ".join(val) + "\n"
                elif isinstance(val, str):
                    full_text += val + "\n"

            links = extract_wikilinks(full_text)
            for link in links:
                target_id = normalize_id(link)
                if target_id and target_id != node_id:
                    edge = tuple(sorted([node_id, target_id]))
                    edges.add(edge)

    for proj_id, role_links in project_role_links.items():
        if proj_id not in nodes:
            continue
        for role_ref in role_links:
            role_id = normalize_id(role_ref)
            if role_id in nodes and "experience" in nodes[role_id]:
                nodes[proj_id]["experience"] = nodes[role_id]["experience"]
                break
        if "experience" not in nodes[proj_id]:
            if any(r.lower() == "personal" for r in role_links):
                nodes[proj_id]["experience"] = "personal"
            else:
                nodes[proj_id]["experience"] = "professional"

    valid_ids = set(nodes.keys())
    filtered_edges = [
        {"source": e[0], "target": e[1]}
        for e in edges
        if e[0] in valid_ids and e[1] in valid_ids
    ]

    skill_experiences = {}
    for e in filtered_edges:
        for side, other in [(e["source"], e["target"]), (e["target"], e["source"])]:
            if side in nodes and nodes[side]["type"] == "skill":
                if other in nodes and "experience" in nodes[other]:
                    skill_experiences.setdefault(side, set()).add(nodes[other]["experience"])

    for skill_id, exp_set in skill_experiences.items():
        nodes[skill_id]["experience"] = sorted(exp_set)

    for n in nodes.values():
        if n["type"] == "skill" and "experience" not in n:
            n["experience"] = ["professional"]

    graph = {
        "nodes": list(nodes.values()),
        "edges": filtered_edges,
        "meta": {
            "total_nodes": len(nodes),
            "total_edges": len(filtered_edges),
            "types": {
                t: sum(1 for n in nodes.values() if n["type"] == t)
                for t in ["skill", "project", "role", "education"]
            },
        },
    }

    out_path = VAULT / "graph.json"
    with open(out_path, "w") as f:
        json.dump(graph, f, indent=2)

    print(f"Generated {out_path}")
    print(f"  Nodes: {graph['meta']['total_nodes']}")
    print(f"  Edges: {graph['meta']['total_edges']}")
    for t, count in graph["meta"]["types"].items():
        print(f"    {t}: {count}")


if __name__ == "__main__":
    build_graph()
