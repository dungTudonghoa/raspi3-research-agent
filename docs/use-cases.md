# Use cases

## UC1: Basic question

Human enters question in an authorized client. Pi authenticates local caller and validates length. It forwards text over HTTPS to configured external AI API, receives answer, and returns it. No local AI model executes.

## UC2: Failed provider

External API times out, key is invalid, billing exhausted, or connectivity fails. Pi returns sanitized HTTP 502. Human inspects device journal and provider account; no invented answer or secret output.

## UC3: Unauthenticated request

Unauthorized client sends question. Pi returns 401 without contacting external AI.

## UC4: Research source preparation (separate workflow)

A separate workstation collects publicly permitted YouTube subtitles with timestamps and PDFs, after which Human reviews and uploads sources to Gemini NotebookLM. This is not a Pi operation or a live NotebookLM connection.

## UC5: Development loop

ChatGPT Web proposes change via GitHub PR. Human reviews, merges after CI, installs on real Pi, runs diagnostics and sends sanitized logs. AI analyzes; Human verifies fix.
