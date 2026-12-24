---
name: initialize-repo
description: Initialize a repository with Git, a starter README, and project instructions for coding agents. Use for new repo setup, making a repo agent-ready, drafting its README, or publishing it to GitHub.
---

# Initialize repo

For a new repo, start with `README.md`, a root `AGENTS.md`, and a `.gitignore` matched to the project. For a narrower request, such as drafting a README or connecting a remote, do just that part.

1. Read the project instructions and check the Git root and any existing remotes. Confirm the intended root if the project sits inside another repo and the scope is unclear. Initialize Git if needed for the requested setup and follow any established branch naming convention.
2. Write or update `README.md` with the project's purpose, prerequisites, and shortest working path to running or using it. Adapt the [app template](assets/app-readme.md) or [tool and skill collection template](assets/tool-readme.md). Preserve useful existing content.
3. Create or merge a concise root `AGENTS.md`. Identify where to edit, any generated files and their sources, and the commands and working directories for checking a change. Verify these against manifests, scripts, or CI. Link to the README for shared setup steps. In an empty repo, record what the user has established and add commands once they exist. See the [AGENTS.md convention](https://agents.md/).
4. Add `.gitignore` entries for local configuration, dependencies, and generated output the project keeps out of Git. If setup requires environment variables, provide a tracked `.env.example` with the required names and safe sample values. Before a first commit, review the staged files for secrets and build output.
5. When GitHub setup is requested, connect the specified repo or create one once the owner, name, and visibility are clear. When publishing, check the destination, verify the first push, and report the repo URL.

## Architecture guidance

When setting up `AGENTS.md`, link the project's architecture guide, including a documentation site if the project uses one. Include a rule to read it before changing backend or infrastructure contracts, raise conflicts, record agreed revisions alongside the change and verify the result against the guide.

If no guide exists, include the instruction to start `docs/architecture.md` with the first agreed decision. If decisions are already settled, document them now with known reasons, tradeoffs, constraints and how to check them. Distinguish planned work from implemented behavior. Use `document-architecture` when available.

## Tool-specific instructions

Keep shared guidance in `AGENTS.md`. Preserve existing tool-specific rules and add files only for a client the project uses.

- **Claude Code** can load `AGENTS.md` directly in supported sessions. When the project's Claude setup needs `CLAUDE.md`, import the shared file with `@AGENTS.md` in the root `CLAUDE.md` and retain any Claude-specific instructions. [Claude Code project instructions](https://code.claude.com/docs/en/memory#agentsmd)
- **GitHub Copilot** supports `.github/copilot-instructions.md` for repository-wide guidance. Add it when the team needs instructions for a Copilot feature that reads that file. [GitHub Copilot repository instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions)
