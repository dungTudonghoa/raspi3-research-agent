# ADR 0002 — NotebookLM is an optional curated knowledge store

Status: Accepted scope clarification, 2026-12-04.

## Decision
The source preparation workflow collects allowed PDFs and YouTube caption transcripts with timestamps on a workstation. Human reviews them; the canonical interoperable archive is stored in Google Drive with source hashes and URLs. Human may additionally import them into Gemini NotebookLM. ChatGPT Web may retrieve archive files through its existing Google Drive connection, but **direct querying of notebook contents is not implemented**.

## Why
The goal is to improve ChatGPT Web research context, not to involve Raspberry Pi in data processing. NotebookLM account-specific API access cannot be assumed, while Drive provides an already connected document bridge.

## Consequences
Duplicate archival storage may be needed; NotebookLM-derived answers are not automatically synchronized to ChatGPT. Human retains a review gate before publishing/import.
