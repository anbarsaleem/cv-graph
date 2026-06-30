---
title: Multi-Node Homelab
created: 2026-06-28
updated: 2026-06-30
type: project
tags: [project, infrastructure, devops]
role: [[Personal Homelab]]
skills: [[Go]], [[Terraform]], [[Ansible]], [[Kubernetes]], [[Prometheus]], [[Grafana]], [[GitHub Actions]], [[Tailscale]], [[Linux]], [[Docker]], [[IaC]], [[Monitoring]], [[Observability]], [[Bash]]
metrics: ["Self-managed Kubernetes cluster across 4 nodes", "8 Ansible playbooks for provisioning and hardening", "Full Prometheus + Grafana observability stack", "GitHub Actions CI/CD for infra repos", "Zero-downtime rolling deployments"]
---

# Multi-Node Homelab

## Overview
IaC pipeline: 8 Ansible playbooks for LXC/KVM provisioning, SSH hardening, secrets management (Ansible Vault), zero-downtime rolling deployments. Self-managed Kubernetes cluster with pod scheduling, resource limits, service networking. Prometheus + Grafana observability stack with custom dashboards, alerting, node exporters. Tailscale MagicDNS for zero-config service discovery across 4 nodes. GitHub Actions CI/CD for infra repos with automated linting and deployment.

## Skills Used
[[Go]], [[Terraform]], [[Ansible]], [[Kubernetes]], [[Prometheus]], [[Grafana]], [[GitHub Actions]], [[Tailscale]], [[Linux]], [[Docker]], [[IaC]], [[Monitoring]], [[Observability]], [[Bash]]

## Metrics
- Self-managed Kubernetes cluster across 4 nodes
- 8 Ansible playbooks for provisioning, SSH hardening, secrets management
- Full Prometheus + Grafana observability stack with custom dashboards and alerting rules
- GitHub Actions CI/CD for infra repos with automated linting and deployment
- Zero-downtime rolling deployments
- Tailscale MagicDNS for zero-config service discovery

## Resume Bullets

- Provisioned and managed a self-hosted Kubernetes cluster using Terraform and Ansible IaC (8 playbooks for LXC/KVM provisioning, SSH hardening, secrets via Ansible Vault, zero-downtime rolling deployments), with pod scheduling, resource limits, and service networking
- Built a Prometheus + Grafana observability stack with custom dashboards, alerting rules, and node exporters across 4 nodes; automated infrastructure linting and deployment via GitHub Actions CI/CD
- Self-managed Kubernetes cluster with Prometheus + Grafana observability, custom alerting rules, and IaC pipeline (Terraform, Ansible) for automated provisioning across 4 nodes
- Authored 8 Ansible playbooks automating the full infrastructure lifecycle: LXC/KVM provisioning, SSH hardening, secrets management (Ansible Vault), and zero-downtime rolling deployments
- Built GitHub Actions CI/CD pipelines for infrastructure repos with automated linting, validation, and deployment on every push

## Related Projects
[[GPU Inference Server]]

## Context
Built during [[Personal Homelab]]. July 2025 - Present.
