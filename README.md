# Agent Skills

I use the Engineering plugin in Codex and Claude Code to review changes, write regression tests, verify app behavior, and prepare pull requests. Install it once and use its skills across projects.

- [Initialize repo](plugins/engineering/skills/initialize-repo/SKILL.md) sets up Git, connects GitHub when requested, and provides short README templates for apps and tools.
- [Review change](plugins/engineering/skills/review-change/SKILL.md) checks a diff against the requested behavior and reports findings with their trigger, location, and impact.
- [Test app](plugins/engineering/skills/test-app/SKILL.md) selects, writes, and runs unit, integration, and UI regression tests for Python APIs, React websites, native mobile apps, and Flutter.
- [Verify](plugins/engineering/skills/verify/SKILL.md) takes a Linear ticket and checks each acceptance criterion against the build.
- [Smoke test](plugins/engineering/skills/smoke-test/SKILL.md) runs the app's core flows on a build. It needs no ticket.
- [Verify app](plugins/engineering/skills/verify-app/SKILL.md) walks the affected user journeys and records what passed, failed, or still needs a runtime check.
- [Create PR](plugins/engineering/skills/create-pr/SKILL.md) drafts, opens, or updates a pull request using the final diff and actual verification results.

For example, if a signup form loses input on a rejected submission, ask **Test app** to reproduce it and add regression coverage. Use **Verify app** to walk the signup journey in a browser and **Create PR** to include the results.

## Install

### Codex

```sh
codex plugin marketplace add keyanfayaz/agent-skills
codex plugin add engineering@keyan-agent-skills
```

Start a new session and use `$engineering:create-pr`.

### Claude Code

```sh
claude plugin marketplace add keyanfayaz/agent-skills
claude plugin install engineering@keyan-agent-skills
```

Start a new session and use `/engineering:create-pr`.

Try `$engineering:test-app` in Codex or `/engineering:test-app` in Claude Code with a request such as “Cover the React form and the FastAPI validation error it displays.” Use `review-change` or `verify-app` for the other workflows. To use a skill on its own, copy its whole folder from [skills](plugins/engineering/skills) into a supported skills directory. Each follows the [Agent Skills specification](https://agentskills.io/specification).

For a ticket, use `$engineering:verify ENG-123` in Codex or `/engineering:verify ENG-123` in Claude Code, replacing the example ID with your own. For a build check, use `$engineering:smoke-test` or `/engineering:smoke-test` and identify the build.

## Project guidance

Use the optional [project setup guide](plugins/engineering/docs/setup.md) and [AGENTS.md template](plugins/engineering/templates/AGENTS.md) when a repo needs its own commands, conventions, or verification instructions. The plugin also includes [coding style](plugins/engineering/skills/create-pr/references/coding-style.md), [setup preferences](plugins/engineering/skills/create-pr/references/setup-preferences.md), [working conventions](plugins/engineering/docs/preferences.md), and [open decisions](plugins/engineering/docs/pending.md).

For GitHub Actions, use the [Playwright CI guide](plugins/engineering/skills/test-app/references/playwright-router.md) to run an existing browser suite and collect failure evidence.

The review and verification skills and project guidance came from [KF Stack](https://github.com/keyanfayaz/kf-stack/tree/d04fe99d8f783b5da2618f9e7aa313ea8dfef424). The optional [Things AppleScript adapter](https://github.com/keyanfayaz/things-applescript) is maintained separately.

## Add a skill

Add `plugins/engineering/skills/<skill-name>/SKILL.md` with a matching `name` and a `description` that says when to use it. Keep any linked resources in that skill's folder, and add the skill to the list above.

With Python 3 and `zip` installed, run the tests and build both kinds of archives from the repo root.

```sh
python3 -B -m unittest discover tests
scripts/build-zip.sh dist
python3 -B scripts/build-plugins.py dist
```
