---
title: GPU Inference Server
created: 2026-06-30
updated: 2026-06-30
type: project
tags: [project, ai-ml, infrastructure]
role: [[Personal Homelab]]
skills: [[Docker]], [[Kubernetes]], [[Tailscale]], [[Cloudflare]], [[Linux]], [[Ai]], [[Generative AI]]
metrics: ["4 GGUF models benchmarked (Qwen3-27B, Gemma4-26B, QwQ-32B, Devstral-24B)", "Profiled 4K-98K token context sizes", "Zero-exposed-port HTTPS via Cloudflare Tunnel"]
github: "github.com/anbarsaleem/local-llm-server"
---

# GPU Inference Server

## Overview
Deployed and benchmarked 4 GGUF models (Qwen3-27B, Gemma4-26B, QwQ-32B, Devstral-24B) on RTX 3090 Ti, profiling VRAM utilization and KV cache behavior across 4K-98K token context sizes. Containerized with Cloudflare Tunnel (zero-exposed-port HTTPS) and Tailscale ACLs.

**GitHub repo:** [github.com/anbarsaleem/local-llm-server](https://github.com/anbarsaleem/local-llm-server)

## Skills Used
[[Docker]], [[Kubernetes]], [[Tailscale]], [[Cloudflare]], [[Linux]], [[Ai]], [[Generative AI]]

## Metrics
- 4 GGUF models benchmarked (Qwen3-27B, Gemma4-26B, QwQ-32B, Devstral-24B)
- Profiled VRAM utilization and KV cache behavior across 4K-98K token context sizes
- Identified hybrid DeltaNet attention as key to 4x context-per-GB efficiency vs standard transformers
- Zero-exposed-port HTTPS via Cloudflare Tunnel

## Resume Bullets

- Deployed and benchmarked 4 LLM models on RTX 3090 Ti, profiling VRAM utilization and KV cache behavior across 4K to 98K token context sizes
- Containerized serving infrastructure with Docker, Cloudflare Tunnel for zero-exposed-port HTTPS, and Tailscale ACLs for network access control
- Profiled VRAM utilization and KV cache behavior across 4K to 98K token context sizes to inform compute placement decisions

## Related Projects
[[Multi-Node Homelab]]

## Context
Built as part of [[Personal Homelab]]. April 2026 - Present.
