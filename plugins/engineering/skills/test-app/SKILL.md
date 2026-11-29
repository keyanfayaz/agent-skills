---
name: test-app
description: Plan, write, run, or debug unit, integration, and UI regression tests for APIs, websites, and mobile apps. Use for test coverage requests, failing suites, or Playwright CI setup in Python/FastAPI, React/Next.js, native iOS or Android, and Flutter projects.
---

# Test an application

Identify a concrete failure the test should catch. For a request to plan or audit coverage, return the proposed cases and the existing tests that already cover them. For implementation, add the missing checks and run them.

1. Read the project instructions, CI workflow, package or build files, and a nearby test. In a monorepo, identify the affected modules and their working directories. Reuse their runner, fixtures, and commands.
2. Write the expected outcome from the caller's perspective. Choose the narrowest test that exercises the cause of failure. Add a second layer when it proves something the first cannot.
3. For a bug, reproduce it with a focused failing test when feasible. Check that the failure is the expected assertion. After the fix, run the same test and relevant neighboring tests. For new behavior, include a meaningful failure or boundary case when it changes the contract.
4. Keep tests independent. Give each test its own data and control time or external services where needed. Keep the dependency under test real. On a flaky failure, inspect the first failure, fixture lifetime, order, and timing before changing retries or assertions.
5. Report the exact commands, results, runtime or device, real and substituted dependencies, and any blocked checks. Link the failing assertion, trace, or result bundle when it helps explain the result.

| If the possible defect is in… | Exercise… | Example assertion |
| --- | --- | --- |
| A rule or state transition | A unit with fixed inputs | A retry preserves the operation ID. |
| An API, database, or adapter contract | The real collaborating pieces, including serialization or storage when relevant | Repeating a create request leaves one row in the test database. |
| A screen's behavior | The rendered component with realistic providers or a native screen fixture | After a failed save, the form preserves input and offers retry. |
| Routing, platform behavior, or full-system wiring | A browser, simulator, or device on a representative journey | After saving and relaunching, the record can be reopened. |

## Select the relevant guides

| Project evidence | Read |
| --- | --- |
| Python tests, ASGI app, or database access | [Python and FastAPI](references/python-api.md) |
| React, Next.js, DOM components, or browser journeys | [React and web UI](references/react-web.md) |
| Swift package, Xcode project, or workspace | [Native iOS](references/ios.md) |
| Kotlin or Java Android module | [Native Android](references/android.md) |
| Flutter SDK in `pubspec.yaml` | [Flutter](references/flutter.md) |
| Playwright suite on GitHub Actions and a request for failure evidence or AI triage | [Playwright Router Action](references/playwright-router.md) |

For a React client and FastAPI service, for example, use both guides. A mocked error response proves the form retains input. An API test proves which error the service returns. Run one journey against the real test service if the risk is that the client sends a different payload than the server accepts.

For an acceptance walkthrough or visual sign-off, use the project's verification profile. The companion `verify-app` skill can record criteria, observations, and screenshots.
