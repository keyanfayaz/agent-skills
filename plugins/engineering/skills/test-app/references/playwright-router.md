# Playwright evidence in GitHub Actions

Use Keyan's Playwright Router Action in a consumer repo that already runs Playwright. First run the suite directly and confirm that its server, browsers, test data, and reporters work. Use the composite action as the step that runs that suite so CI executes it once.

In a job with checkout, locked dependencies, and matching Playwright browsers already installed, this step runs a repository-root npm project with the upstream README's commit pin. Adapt the command to the actual package manager, working directory, and Playwright config. Keep test credentials and customer data out of logs and uploaded traces.

```yaml
- name: Run Playwright
  uses: keyanfayaz/playwright-router-action@8162b485615eef11a0f19a888288adc128a51515
  with:
    mode: 'off'
    test-command: npx playwright test
```

| Mode | When to use it |
| --- | --- |
| `off` | Run tests and collect local evidence without a model call or provider key. Publish the configured Playwright report or traces in an `if: always()` artifact step if reviewers need them. |
| `failure-analysis` | Send compact failure evidence to a configured provider on a failed run. Use a CI secret for the key and check what evidence the provider receives. |
| `review` | Request a model summary even on a passing suite for an explicit review. |
| `test-plan` | Use when the project explicitly wants generated specs committed and PR checkboxes edited. Follow the upstream writeback example for same-repository PRs, token permissions, and generated-commit guards. |

For the normal suite modes, keep the propagated Playwright exit status as the CI result. Inspect the assertion and trace before acting on a model's diagnosis. The action's own HTML report is generated in AI modes. With `off`, configure the Playwright HTML reporter in the consumer project if an HTML report is needed. The action's `app-url` input supplies model context. Configure the test server in Playwright.

[Project and README](https://github.com/keyanfayaz/playwright-router-action) · [Pinned action inputs and outputs](https://github.com/keyanfayaz/playwright-router-action/blob/8162b485615eef11a0f19a888288adc128a51515/action.yml) · [Integration guide](https://github.com/keyanfayaz/playwright-router-action/blob/main/GUIDE.md) · [Consumer workflow examples](https://github.com/keyanfayaz/playwright-router-action/tree/main/examples)
