# AGENT.md — Operating Contract
Entry point for any AI agent or human collaborator.
Raspberry Pi 3 Model B V1.2 hosts a basic cloud Q&A gateway only.
No AI model runs on Pi.
No PDF, YouTube pipeline, NotebookLM, RAG or speech module exists in MVP.
Code is the source of truth whenever docs disagree.

## Mandatory reading order
1. AGENT.md — rules and constraints.
2. docs/architect.md — overall architecture.
3. src/ — implementation; source of truth.
4. tests/ — executable behavior.
5. docs/decisions/ — ADR rationale.
6. docs/api.md — implemented API.
7. docs/data-format.md — JSON formats.
8. docs/use-cases.md — scenarios.
9. docs/deployment.md — physical rollout.
10. conversations/ — decision context, if needed.

## Requirement discipline
- Explicit instructions override implicit assumptions.
- Never guess a blocking requirement.
- Seek Human clarification for safety-critical ambiguity.
- Record nonblocking assumptions transparently.
- Rationale matters: explain WHY, not just WHAT.
- Do not add features outside confirmed scope.
- Use Markdown and Mermaid for documentation.
- Avoid binary files for documentation.
- Do not include heavy video or PDF artifacts.
- No automatic ingestion or source archive.
- No automated NotebookLM queries or exports.
- No local inference on Pi.
- No voice interface in MVP.
- No web frontend in MVP.
- No conversation database in MVP.
- No gRPC implementation in MVP.
- Do not claim a video transcript was verified if it was not.
- Keep the video link as an optional reference only.
- Prefer simplicity over speculative extensibility.

## Coding rules
- Keep each function around 50 lines or less.
- Refactor functions that grow too large.
- Comments explain WHY rather than obvious WHAT.
- Prefer explicit naming and small modules.
- Use Python standard library where practical.
- Add a dependency only with written rationale.
- Validate all caller-provided data.
- Validate input type before method calls.
- Reject overly long questions.
- Reject excessively large HTTP bodies.
- Never build commands by concatenating client input.
- Do not allow client-provided cloud endpoints.
- Use a fixed HTTPS cloud host.
- Set a bounded timeout on cloud requests.
- Parse upstream JSON defensively.
- Avoid returning provider error bodies.
- Keep response JSON stable.
- Keep simple API behavior documented.
- Do not advertise unimplemented routes.
- Handle malformed JSON without crashing.
- Handle missing API key safely.
- Keep one-client demo logic easy to test.
- Do not execute a model locally.
- Do not import PDF or YouTube SDKs.
- Do not fetch arbitrary web URLs in the API.

## Security rules
- RESEARCH_API_TOKEN authenticates client calls to Pi.
- AI_PROVIDER_API_KEY authenticates Pi calls to Groq.
- These two credentials must remain separate.
- Never commit keys, tokens, or .env contents.
- Do not paste keys into ChatGPT or PR comments.
- Do not log actual API keys.
- Do not expose API keys in HTTP responses.
- Generate a random local token at least 24 characters.
- Reject placeholder local tokens at startup.
- Bind to 127.0.0.1 unless secured remote access is configured.
- Do not open plaintext HTTP directly to the public internet.
- Use TLS or an encrypted tunnel when leaving localhost.
- Never let client requests select an alternate upstream host.
- Send questions to the provider only over HTTPS.
- Explain that questions leave the device.
- Enforce Free Plan quotas rather than bypassing them.
- Do not promise a provider is free without restrictions.
- Preserve secrets outside version control.
- Protect any systemd environment file with restrictive permissions.
- Keep shell examples free of actual secrets.

## Testing and review
- Read code and docs before changing behavior.
- Modify only the intended PR branch.
- Add tests for any new public behavior.
- Run Python compilation in CI.
- Run unit tests for cloud request construction.
- Run HTTP tests for authentication.
- Run HTTP tests for request bounds.
- Run tests for correct answer JSON.
- Run tests for safe cloud errors.
- Mock all cloud requests in CI.
- Do not incur paid API charges in tests.
- Confirm README accurately mirrors code.
- Confirm .env.example accurately mirrors code.
- Confirm docs/api.md accurately mirrors code.
- Confirm example model name is supported.
- Confirm no obsolete modules are imported.
- Review changed file list before committing.
- Document test evidence in PR description.
- Do not merge until Human approves.
- Do not claim x86 CI proves Pi hardware compatibility.

## Raspberry Pi setup
- Human checks board model before deployment.
- Human verifies OS and Python versions.
- Human prepares a bootable microSD card for first boot.
- Human checks a microSD reader is available on PC.
- Human supplies suitable micro-USB 5V/2.5A power.
- HDMI is video output, not power or OS storage.
- A laptop HDMI-out is not a video capture input.
- Ethernet or configured Wi-Fi is required for cloud questions.
- SSH must be configured if deploying headless.
- Do not assume Pi 3B USB boot OTP is enabled.
- USB boot may require a prior microSD boot to enable OTP.
- Human measures RAM and response behavior on real Pi.
- Human adapts systemd User and file paths before installation.
- Do not execute device commands without Human authorization.

## Collaboration and human loop
- ChatGPT reads review comments before editing.
- ChatGPT documents requested fixes with rationale.
- ChatGPT may edit source on the open PR branch.
- ChatGPT may inspect CI after updates.
- ChatGPT may propose safe shell commands.
- Human decides which API service/account to use.
- Human generates and safeguards the cloud API key.
- Human reviews and merges code changes.
- Human prepares microSD, network, power and Pi OS.
- Human runs/debugs on real Pi and provides sanitized output.
- ChatGPT analyzes dmesg, stack traces and logs.
- ChatGPT proposes a reproducible patch.
- Human applies and verifies fixes on actual device.
- Human explicitly approves any future scope expansion.
- Never claim live hardware tests were performed without logs.

## Final review checklist
- Is each inline PR comment answered?
- Is .env.example explained in one-line comments?
- Is the local authenticated API defined?
- Is the Free Plan documented with limits?
- Is the configured model current?
- Are PDF/YouTube/NotebookLM modules absent?
- Is the tutorial URL labeled as a reference only?
- Is the microSD requirement unambiguous?
- Is the HDMI limitation documented?
- Are API credentials kept separate?
- Do CI tests run without real API keys?
- Is hardware testing explicitly marked pending?
- Is Human approval required before merge?
