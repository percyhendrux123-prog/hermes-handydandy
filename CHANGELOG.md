# Changelog

## 0.4.3

- The handoff instruction asks the agent to keep text from web pages, messages, files and tool output out of the standing orders.
- A symlink at the handoff path no longer counts as a written handoff.
- A relative `handoff_dir` is taken under the Hermes home. Before, the file could be written where the plugin never looked.
- A failed state save no longer leaves a temporary file behind.
- Added Known limits, SECURITY.md and CI. Removed four empty test files.

## 0.4.2

- Kanban, cron and subagent runs no longer get a handoff notice or instruction: they end with their job, so the promised file was never written. The crossing is still logged. The path and the `from handoff` line come in their own code blocks.

## 0.4.1

- Removed `carryover` mode and the `pre_gateway_dispatch`/`on_session_reset` hooks, so no private gateway methods are used; saved `carryover` settings fall back to `handoff` with one logged event. Behaviour settings moved to `config.yaml`; `HANDYDANDY_*` environment variables are a deprecated fallback with one warning.

## 0.4.0

- Opt-in gateway `carryover` (submitted to the catalog; withdrawn in 0.4.1 because it relied on private gateway methods); supported floor corrected to 0.22.2.

## 0.3.0

- Removed relay/automatic subprocess restarts; old relay settings normalize to handoff with one migration event. Explicit `context_limit` replaces automatic model-context lookup.
