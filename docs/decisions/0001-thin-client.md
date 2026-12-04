# ADR 0001 — Pi is an external-inference gateway

Status: Accepted as user-scoped MVP, 2026-12-04.

## Decision

Raspberry Pi 3 Model B V1.2 hosts only a lightweight authenticated text Q&A HTTP endpoint. Inference is outsourced to the configured cloud AI provider. It does **not** run local model weights, process documents or query NotebookLM.

## Why

Limited 1 GB RAM and CPU; user's explicit instruction favors simplicity, stable resource use, and an API key. Separate research preparation stays on workstation; Human handles NotebookLM import.

## Consequences

Internet, cloud provider credentials, price and availability are operational dependencies. Questions leave the Pi for the selected provider. Offline Q&A is unavailable. Model switching remains a configuration change, not a user-provided arbitrary URL.
