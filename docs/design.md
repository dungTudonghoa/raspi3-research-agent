# Design and scope boundary

## Core

Python standard-library `http.server` for a single trusted operator's Pi 3. Fixed HTTPS API endpoint, bearer-token check, bounded JSON body, bounded provider timeout. Low dependency footprint is more important than feature richness.

## Secrets

`RESEARCH_API_TOKEN` authenticates the local client. `AI_PROVIDER_API_KEY` authenticates only Pi -> cloud. Never send cloud API key to browser or Git. Use file permissions and environment variables for device configuration.

## Future refactoring

The older research intake modules are currently unreferenced by the runtime and should be relocated to an independently deployed workstation pipeline under a separate reviewed PR. Do not activate these modules on Pi. Do not advertise PDF/video endpoints or NotebookLM query support.
