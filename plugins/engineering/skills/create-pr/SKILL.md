---
name: create-pr
description: Draft, open, or update a pull request using the final diff, repository template, and actual verification results. Use when asked to prepare, create, or revise a PR.
---

# Create PR

1. Read the repository instructions and PR template. Check the base, the head, the complete diff between them, and which verification actually ran.
2. Follow the user's writing preferences and the repository's template. Write a specific title and a few short bullets explaining what changed and why it matters. Include implementation details only when they affect the reviewer's decision. Use `Summary` and `Validation` headings when the format is open.
3. Summarize meaningful verification results and material gaps. When the change relies on compatibility, name the affected consumer, what must still work for them, and which check exercised it or what remains unverified. Link to supporting evidence when the reviewer needs more detail.
4. For a request to draft copy, return the title and body. For a request to open or update a PR, check for an existing PR for that head, then use the repository's PR tool or `gh` to perform the requested action. If a push is needed, verify the head contains the intended changes before pushing it.
5. Pass the body as a structured field or with `gh --body-file` to preserve line breaks. Read back the saved PR, check its title, formatting, and base, and return its link.

See [setup preferences](references/setup-preferences.md) when asked how to save writing preferences. See [coding style](references/coding-style.md) when the request also involves changing code.
