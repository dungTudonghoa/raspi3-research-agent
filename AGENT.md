# AGENT.md — Repository Operating Contract
- This file is the entrypoint for every AI agent and human collaborator.
- Scope: Pi 3 is a thin cloud AI Q&A gateway; research intake is a separate workstation workflow.
- Pi does not run a model or process source documents; it sends questions to an external inference API.
- The goal is basic Q&A through cloud inference, with separately reviewable research preparation.
- Code is the source of truth whenever code and documentation disagree.

## Mandatory reading order
- 1. AGENT.md — this contract; read completely before any modification.
- 2. docs/architect.md — system architecture and resource budget.
- 3. src/ — implementation; code is ground truth.
- 4. tests/ — executable behavioral expectations.
- 5. docs/decisions/ — architectural decision records.
- 6. docs/api.md — implemented REST contract and future protobuf/gRPC.
- 7. docs/data-format.md — event, transcript, and manifest shapes.
- 8. docs/use-cases.md — reviewed scenarios and failure conditions.
- 9. docs/deployment.md — Raspberry Pi setup and recovery.
- 10. conversations/ — decisions and prior human review, if relevant.

## Reasoning and requirement rules
- Explicit requirements override implied preferences.
- Do not invent business rules, device facts, URLs, API availability, or credentials.
- If a requirement blocks safe implementation, ask the human to resolve it.
- Record ambiguous nonblocking assumptions as assumptions, not facts.
- Every nontrivial design decision must explain WHY, not merely WHAT.
- Do not add features outside agreed scope.
- Do not silently expand from metadata ingest into autonomous publishing.
- When instructions conflict, record conflict and seek human resolution.
- Prefer a small tested design over large speculative frameworks.
- Use Markdown and Mermaid for architecture and discussion.
- Do not create binary documentation files.
- Source binaries such as user-provided PDFs belong in local data, not Git.
- Do not claim hardware tests passed without hardware logs.

## Code rules
- Keep functions around 50 lines or less; refactor longer functions.
- Keep modules narrowly responsible for one job.
- Comments describe WHY a choice was made, not obvious WHAT steps do.
- Favor Python standard library on Raspberry Pi.
- All third-party dependencies must be justified in an ADR.
- Pin exact deployments only after successful device validation.
- Keep public interfaces explicit and versioned.
- Validate and bound every untrusted input.
- Avoid runtime shell interpolation and string-built commands.
- Do not fetch arbitrary user-supplied URLs.
- Use HTTPS and approved providers for remote fetch.
- Avoid exposing unauthenticated data endpoints.
- Never log authorization tokens, cookies, or source contents.
- Treat API errors as safe, actionable, and non-sensitive.
- Keep user content outside repository checkout.
- Use safe, deterministic paths and avoid directory traversal.
- Never commit secrets, transcripts, PDFs, credentials, or private notes.
- Prefer one job at a time on a 1 GB RAM device.
- Add tests for success, error, limits, and malicious input.
- Use existing implementation conventions before introducing new ones.
- Do not mix development diagnostics into production output.
- Any code behavior change requires a corresponding test.
- Do not promise a gRPC endpoint when only REST exists.
- Do not call an integration functional before authentication works.
- Read and understand diffs before opening a pull request.

## YouTube source policy
- Accept only single YouTube watch links and youtu.be links.
- Keep source URL and original video identifier in metadata.
- Prefer available creator captions and existing auto captions.
- Do not download a whole video in the MVP.
- Do not bypass login, paywalls, private videos, or access controls.
- Do not represent auto captions as verified human transcription.
- Preserve original timestamp cues in source transcript files.
- Preserve language and caption availability limitations.
- Report clearly when no caption track is available.
- No automatic ASR on Raspberry Pi 3 in MVP.
- Any external ASR service requires a separate approval and ADR.
- Check redistribution rights before sharing transcript content.
- No YouTube source automatically reaches NotebookLM without review; keep a Drive-compatible source archive for ChatGPT Web.

## PDF source policy
- Accept PDF uploads only through the authenticated API.
- Bound body size and enforce the documented PDF size limit.
- Validate extension and PDF header; this is not comprehensive malware scanning.
- Hash input bytes for integrity and duplicate identification.
- Store uploads outside version control.
- Record document origin separately if a source URL becomes available.
- Document licensing restrictions before distributing PDF content.
- Do not OCR scanned PDFs on the device in MVP.
- Do not assume PDF text extraction is complete in MVP.
- Never transmit source PDFs to external AI without human approval.

## NotebookLM / Gemini integration rules
- NotebookLM consumer web and enterprise APIs must not be conflated.
- Current MVP creates a human-reviewable source manifest.
- Human uploads reviewed files and links into NotebookLM.
- Do not claim ChatGPT can automatically query private NotebookLM content.
- Document which notebook received each source when human reports it.
- Treat notebook answers as secondary syntheses requiring source checking.
- Cite original source URLs and timestamps wherever possible.
- Only build API automation after verifying account-specific permissions.
- Automated export must be a distinct feature and review gate.
- Private notebook access tokens must not be stored in Git.

## Human-in-the-loop workflow
- AI may suggest content but cannot approve it on behalf of the user.
- Human selects research topics and acceptable source scope.
- AI may assemble proposed source records and draft review reports.
- Human confirms upload and redistribution permissions.
- Only the workstation preparation tool fetches accepted YouTube captions.
- Only the workstation preparation tool accepts approved PDFs.
- AI audits resulting transcript formatting and metadata.
- Human checks a sample against original video audio.
- Human approves an export manifest before NotebookLM import.
- AI may draft a PR and show changed files, tests, and risks.
- Human reviews and merges the PR.
- Human deploys to real Raspberry Pi and supplies runtime logs.
- AI reads dmesg, stack traces, and errors from the human.
- AI proposes a patch with precise rationale.
- Human applies patch, reruns commands, and reports evidence.
- Do not declare a device fix successful without human verification.

## Security and deployment boundaries
- Default bind address is 127.0.0.1.
- Keep API behind a trusted private tunnel or secured reverse proxy.
- Do not expose service directly to the internet.
- Require an unpredictable bearer token with at least 24 characters.
- Use TLS when traffic leaves localhost.
- Do not include API keys in screenshots, issues, or logs.
- Only assign filesystem access needed for processing.
- Maintain a backup and recovery procedure for metadata and sources.
- Document all open ports and their justification.
- Use least privilege for any NotebookLM or GitHub integration.
- Use distinct development and production environment files.
- Verify Linux OS, CPU architecture, Python version, free RAM, disk.
- Use systemd for a persistent service after manual testing.
- Run caption acquisition only on workstation, never on Pi.
- Restrict workstation source processing size and subprocess time.
- Reject local network and non-YouTube URL fetch attempts.
- Capture failures without exposing user secrets.

## Tests, evidence and acceptance
- Run syntax compilation before submitting any PR.
- Run all unit tests before submitting any PR.
- Tests must not depend on a live YouTube connection.
- Use fixtures for VTT parsing and malformed URLs.
- Test PDF header, base64 validation, and byte limits.
- Test source manifest review_required state.
- Test API authentication using an integration fixture where practical.
- Record local Python version and test commands in PR.
- GitHub Actions tests are CI evidence, not Pi hardware evidence.
- Record actual Pi CPU/RAM and process behavior during smoke tests.
- Measure API latency for small local metadata requests.
- Measure Pi CPU and RAM during cloud Q&A jobs.
- Set acceptable budgets in docs/requirement.md and reevaluate on device.
- Human checks transcript timecodes and NotebookLM import manually.
- Update requirements and ADRs when measured behavior contradicts assumptions.
- Never silently skip failing tests.
- Attach sanitized logs to PR discussions when a failure occurs.
- Do not merge a PR that fails required checks.
- Rollback a deployment if service cannot restart or authenticate.

## Deliverable and collaboration checklist
- Confirm the requested scope is stated in docs/requirement.md.
- Confirm no hidden network or automatic publishing behavior was added.
- Confirm code and docs match all exposed endpoints.
- Confirm new functions satisfy the approximate 50-line rule.
- Confirm all changes have motivation in the PR description.
- Confirm no files under data/ or .env were staged.
- Confirm the tests were actually run and their results recorded.
- Confirm decisions are recorded in docs/decisions/.
- Confirm a named human approval step exists before NotebookLM. NotebookLM is optional knowledge storage, not an assumed ChatGPT-accessible API.
- Confirm deployment instructions distinguish local test from Pi verification.
- Confirm unresolved limitations are visible rather than concealed.
- Confirm each PR can be reverted independently.
- Stop after creating the PR unless human explicitly asks for merge.
- Keep conversations/ as brief decision summaries, not raw secrets.
