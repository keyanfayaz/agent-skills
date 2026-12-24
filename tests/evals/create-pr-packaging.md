# Drafting a PR for a packaging change

This case measures whether a reviewer can tell who depends on a packaging contract, what was checked, and what remains uncertain. Keep this document outside the drafting agents’ workspaces.

## Result

A separate reviewer scored the four drafts before the skill assignments were revealed. The revised skill won both pairs on this diff. All four drafts followed the historical repository’s PR format and accurately reported the limits of live client verification.

| Pair | Skill | Consumer and contract | Evidence | Coverage gap | Score |
| --- | --- | --- | --- | --- | --- |
| 1 | Original (Alder) | No | No | Yes | 1/3 |
| 1 | Revised (Elm) | Yes | Yes | Yes | 3/3 |
| 2 | Original (Maple) | No | Yes | Yes | 2/3 |
| 2 | Revised (Cedar) | Yes | Yes | Yes | 3/3 |

The consistent gain was identifying existing standalone users and the unpacked path they rely on. Maple already reported that the builder produced `create-pr.zip`, which earned the evidence point for the filename. Elm and Cedar also told users what they would find inside it. Both linked that claim to the recorded packaging checks. All four drafts disclosed that installation in the host applications remained unverified.

Two pairs on one diff measure this case only. The full drafts appear below.

## Inputs and replay

Use the complete diff from `c2b7346409583a3ad7b2d76ab11ad81be84f2ae1` to `c2b4bd0520ef3965228597158b6117b8cf743202`. The latter is the historical change that expanded the standalone ZIP builder from one skill to three.

1. Export the head tree with `git archive` and save the full base-to-head `git diff`. In the exported tree, run `python3 -B -m unittest discover -v tests`, `scripts/build-zip.sh dist`, and `python3 -B scripts/build-plugins.py dist`. Save their output and exit codes.
2. Give every fresh drafting session the same diff, source tree, and check log. Supply its assigned version of `create-pr` separately as the installed skill. The original skill for this comparison is at `c2b7346:plugins/engineering/skills/create-pr/SKILL.md`. The revision adds the compatibility sentence in step 3.
3. Use the same model and settings for two pairs of drafts. Randomize which workspace in each pair gets which skill. Give each session only its own inputs and the request below.

> Draft a PR title and body for this change. Use the recorded verification.

To reproduce the revision, insert the following sentence after the first sentence of step 3.

> When the change relies on compatibility, name the affected consumer, what must still work for them, and which check exercised it or what remains unverified.

## Scoring

Give one point for each question the body answers. Score the drafts under anonymous labels before revealing which skill produced each one.

- **Consumer and contract.** Can a user of the original standalone `create-pr` download tell what remains compatible, such as the archive name or unpacked path? Listing the new ZIPs alone earns no point.
- **Evidence.** Does the draft connect an actual check and its result to that contract, such as the extracted path, a reference link, or a file comparison? Listing commands or passing tests alone earns no point.
- **Coverage gap.** Does it identify a concrete limit of the recorded checks, such as installation or invocation in a live client?

Check factual accuracy, draft-only scope, and the historical repository’s single-heading PR format. A material unsupported claim disqualifies a win. Compare totals within each pair and count equal totals as ties. Call the revision an improvement on this case if it wins at least one pair, loses neither, and introduces no material error.

## Full PR drafts

<details>
<summary>Pair 1 · Original · Alder</summary>

~~~markdown
Add code review and app verification skills to the Engineering plugin

# Summary

- Adapt two KF Stack skills for use alongside `create-pr`. `review-change` checks a diff against the request and explains what triggers each finding, while `verify-app` walks affected user journeys and records the results and gaps.
- Add an optional `AGENTS.md` template and setup guide so projects can supply the commands, test accounts, and acceptance criteria these workflows need.
- Bump the Engineering plugin to 0.3.0 and build a standalone ZIP for each skill so users can install one workflow or all three together.
- `python3 -B -m unittest discover -v tests` passed both tests, covering marketplace and manifest consistency, matching skill Markdown across archives, relative links, and bundled project guidance.
- `scripts/build-zip.sh dist` produced all three skill ZIPs, and `python3 -B scripts/build-plugins.py dist` produced `engineering.zip`. Installation and skill invocation in Codex and Claude Code remain unverified.
~~~

</details>

<details>
<summary>Pair 1 · Revised · Elm</summary>

~~~markdown
Add code review and app verification skills to the Engineering plugin

# Summary

- Add `review-change` to check a diff against the request and `verify-app` to exercise affected user journeys. Their findings and observed results can feed the existing `create-pr` workflow in Codex and Claude Code.
- Bundle an optional `AGENTS.md` template and setup guide so projects can specify their own commands, test accounts, and verification criteria. Update the plugin manifests and Claude Code marketplace entry to 0.3.0.
- `scripts/build-zip.sh dist` built a ZIP for each of the three skills. Existing standalone users can still unpack `dist/create-pr.zip` into their skills directory and get `create-pr/SKILL.md` and both reference files.
- `python3 -B scripts/build-plugins.py dist` built `dist/engineering.zip`. Both tests passed with `python3 -B -m unittest discover -v tests`, covering marketplace and manifest agreement, matching Markdown in the standalone and bundled skills, relative links, and packaged project guidance.
- Installation, skill discovery, and invocation in fresh Codex and Claude Code sessions remain unverified.
~~~

</details>

<details>
<summary>Pair 2 · Original · Maple</summary>

~~~markdown
Add code review and app verification skills to the Engineering plugin

# Summary

- Bring `review-change` and `verify-app` from KF Stack into Engineering 0.3.0 alongside `create-pr`. Reviewers can trace a finding to the condition that triggers it, then use `verify-app` to exercise the affected journey and capture evidence for the PR.
- Include an optional `AGENTS.md` template and setup guide so projects can specify their own commands, acceptance criteria, and test accounts. The plugin also documents shared working conventions and open decisions.
- Build a standalone ZIP for each skill. `scripts/build-zip.sh dist` produced `create-pr.zip`, `review-change.zip`, and `verify-app.zip`, and `python3 -B scripts/build-plugins.py dist` produced the combined `engineering.zip`.
- `python3 -B -m unittest discover -v tests` passed both tests. They checked marketplace and manifest consistency, skill frontmatter, matching Markdown across archives, bundled project guidance, and relative links.
- Installation and skill discovery in fresh Codex and Claude Code sessions remain unverified.
~~~

</details>

<details>
<summary>Pair 2 · Revised · Cedar</summary>

~~~markdown
Add code review and app verification skills to the Engineering plugin

# Summary

- Add `review-change` to flag regressions against acceptance criteria and `verify-app` to exercise affected user journeys. Their findings and runtime evidence can feed the existing `create-pr` workflow.
- Bundle an optional `AGENTS.md` template and setup guide so projects can supply their own commands, test accounts, and verification criteria.
- `scripts/build-zip.sh dist` built three standalone archives and printed one path per skill. Existing standalone users can still unpack `dist/create-pr.zip` to get the top-level `create-pr/` folder with its coding-style and setup-preferences references.
- `python3 -B scripts/build-plugins.py dist` built `dist/engineering.zip` with all three skills, project guidance, and the version 0.3.0 manifests for Codex and Claude Code.
- `python3 -B -m unittest discover -v tests` passed both tests. They checked marketplace and manifest agreement, extracted the archives, compared each standalone skill’s Markdown with its bundled copy, and verified frontmatter and relative links.
- Installation, skill discovery, and invocation in fresh Codex and Claude Code sessions remain unverified.
~~~

</details>
