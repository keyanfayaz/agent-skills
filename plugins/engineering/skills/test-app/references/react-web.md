# React and web UI

Read the package's scripts, lockfile, test setup, and Playwright or Cypress config. Follow the current runner. For a new Vite-based React suite, Vitest plus React Testing Library provides unit and component coverage. Jest also works with Testing Library.

| Risk | Test design |
| --- | --- |
| Pure logic | Run the reducer, parser, or validator in the unit runner and assert its return value. |
| User interaction | Render with the providers the feature uses, including its router when relevant. Use `userEvent.setup()`, await interactions, query by role and accessible name or label, and assert the visible outcome. |
| Client and API interaction | Keep the real request-building code. Use the suite's HTTP mock, such as MSW, to inspect method, path, and payload and return realistic success or error responses. Use a running test API for agreement across both applications. |
| Browser or Next.js runtime | Use Playwright Test or the existing E2E runner for routing, hydration, cookies, and async Server Components. Exercise a built Next.js app when production rendering is the concern. |
| Layout or accessibility | Test the affected viewport and keyboard path. Assert focus or accessible state after interaction. For a visual regression, use a stable browser, fonts, data, and viewport. Review the image diff before accepting a baseline. |

**Example.** For a failed save, return a service error at the HTTP boundary. Submit the form, check the announced error and preserved input, then allow retry and assert success. For a cookie or redirect regression, use a fresh browser context and the real test server.

**Run.** Use the package script and match its runner. Examples with a pnpm lockfile and local binaries are `pnpm exec vitest run path/to/form.test.tsx` and `pnpm exec playwright test path/to/save.spec.ts`. Substitute existing paths and the configured browser project as needed. Reuse Playwright's `webServer` and `baseURL`. Wait for the expected UI state with a web-first assertion. Inspect the trace for a failed run.

For exploratory checks in a project without a command to start both the API and frontend, use the server helper in [Anthropic’s webapp-testing skill](https://github.com/anthropics/skills/tree/main/skills/webapp-testing). Verify that a generated or repaired assertion still catches the original failure when using [Playwright Test Agents](https://playwright.dev/docs/test-agents).

[React Testing Library](https://testing-library.com/docs/react-testing-library/intro/) · [Next.js testing guide](https://nextjs.org/docs/app/guides/testing) · [Vitest and async Server Components](https://nextjs.org/docs/app/guides/testing/vitest) · [Playwright practices](https://playwright.dev/docs/best-practices) · [Visual comparisons](https://playwright.dev/docs/test-snapshots)
