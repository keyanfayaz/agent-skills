---
name: document-architecture
description: Write or update architecture docs when asked to capture a backend or infrastructure design, document a service contract, or record an architecture decision (ADR).
---

# Document architecture

Keep one place where a contributor can find the agreed design, why it matters, and what a change must preserve. For discussion or a draft, return proposed wording without editing the project.

## Find the contract

Follow the project's instructions and README to its existing guide. Edit the source the project maintains, including the source for a docs site. If no guide exists, use `docs/architecture.md`. Link the guide from the project's agent instructions or README. If a hosted page cannot be updated, return a proposed edit for that page and identify what remains unpublished. Avoid a competing local copy.

## Record the decisions

- Trace the affected path through code, schemas, deployment configuration and tests. Describe service responsibilities, infrastructure dependencies, data ownership and interfaces where they constrain future changes.
- Record decisions the user or project has accepted, including designs awaiting implementation. Distinguish those from observed behavior and proposals. If intent is unclear or implementation conflicts with the agreement, surface the discrepancy before changing the contract. Never infer approval or rationale from code alone.
- For each significant decision, state what must remain true, the reason and tradeoff when known, and how to verify it. Link relevant code, configuration or upstream references. Skip routine implementation details.
- Keep short decisions inline. When a choice is costly to reverse or needs its own history, summarize the active decision here and link an [architecture decision record](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions) (ADR). Follow project conventions or use `docs/decisions/`. Mark replaced records as superseded and link their replacements.

**Example of an accepted decision awaiting implementation**

> The orders API will be the only writer to the orders table so all writes enforce the same validation. Imports will depend on API availability. The importer still writes directly. Before rollout, verify that its database role cannot write and that an import succeeds through the API.

## Check the change

Update affected diagrams alongside the text. Check links and run the project's docs checks when available. Compare the final document with the relevant code, configuration and tests. Flag any remaining differences, including unverified deployment claims. Publish externally only when requested.
