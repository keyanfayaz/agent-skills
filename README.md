# Agent Skills

A Claude/Codex plugin for development work. For reviewing changes, writing regression tests, verifying app behavior, and preparing pull requests.

### New project
- [Initialize repo](plugins/engineering/skills/initialize-repo/SKILL.md) sets up Git, a starter README, project-specific ignore rules, and a root `AGENTS.md` with guidance for coding agents. It connects GitHub when requested.

### Development
- [Document architecture](plugins/engineering/skills/document-architecture/SKILL.md) records backend and infrastructure decisions in the project's docs or `docs/architecture.md`.
- [Review change](plugins/engineering/skills/review-change/SKILL.md) checks a diff against the requested behavior and agreed design, then reports findings with their trigger, location, and impact.
- [Test app](plugins/engineering/skills/test-app/SKILL.md) selects, writes, and runs unit, integration, and UI regression tests for Python APIs, React websites, native mobile apps, and Flutter.
- [Verify](plugins/engineering/skills/verify/SKILL.md) takes a Linear ticket and checks each acceptance criterion against the build.
- [Smoke test](plugins/engineering/skills/smoke-test/SKILL.md) runs the app's core flows on a build. It needs no ticket.
- [Verify app](plugins/engineering/skills/verify-app/SKILL.md) walks the affected user journeys and records what passed, failed, or still needs a runtime check.
- [Create PR](plugins/engineering/skills/create-pr/SKILL.md) drafts, opens, or updates a pull request using the final diff and actual verification results.

## How to use

Start a new session and use `/engineering:create-pr`.

Try `$engineering:test-app` in Codex or `/engineering:test-app` in Claude Code with a request such as “Cover the React form and the FastAPI validation error it displays.” Use `review-change` or `verify-app` for the other workflows. To use a skill on its own, copy its whole folder from [skills](plugins/engineering/skills) into a supported skills directory. Each follows the [Agent Skills specification](https://agentskills.io/specification).

For a ticket, use `$engineering:verify ENG-123` in Codex or `/engineering:verify ENG-123` in Claude Code, replacing the example ID with your own. For a build check, use `$engineering:smoke-test` or `/engineering:smoke-test` and identify the build.

## Project guidance

Use the optional [project setup guide](plugins/engineering/docs/setup.md) and [AGENTS.md template](plugins/engineering/templates/AGENTS.md) when a repo needs its own commands, conventions, or verification instructions. The plugin also includes [coding style](plugins/engineering/skills/create-pr/references/coding-style.md), [setup preferences](plugins/engineering/skills/create-pr/references/setup-preferences.md), [working conventions](plugins/engineering/docs/preferences.md), and [open decisions](plugins/engineering/docs/pending.md).

For GitHub Actions, use the [Playwright CI guide](plugins/engineering/skills/test-app/references/playwright-router.md) to run an existing browser suite and collect failure evidence.
