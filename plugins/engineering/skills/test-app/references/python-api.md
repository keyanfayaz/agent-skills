# Python and FastAPI

Inspect `pyproject.toml`, pytest configuration, `conftest.py`, and CI for the environment, runner, markers, and database fixture. Use pytest for a new Python suite when it fits the project. Extend an existing unittest suite in place.

| Risk | Test design |
| --- | --- |
| Business rule or transformation | Call the public function with representative and boundary values. Parametrize cases when they share the same assertion. Use a fixed clock for time-dependent behavior. |
| HTTP contract | Send a request through FastAPI's `TestClient`. Assert the status, response fields clients consume, and the effect of the operation. Include a rejected request when appropriate. Use the client as a context manager for startup and shutdown. |
| Async service or repository | Use the project's async pytest setup. For async API tests, use HTTPX `AsyncClient` with `ASGITransport(app=app)` and a base URL. Run lifespan explicitly when startup initializes resources. |
| SQL behavior, migrations, or transactions | Exercise the real adapter against a disposable instance of the production database engine. Apply migrations, seed minimal data, and read the effect through a fresh session. Isolate per test or worker and clean up even on failure. |

Override external services with FastAPI dependency overrides or existing dependency-injection fixtures. Restore overrides in teardown. For uniqueness, concurrent writes, or rollback behavior, mock at the external service boundary and keep the database real.

**Example.** For retrying a create request, send the same idempotency key twice, check both responses against the API contract, then query the test database from a fresh session to confirm one committed record.

**Run.** In the backend environment, start with `python -m pytest tests/test_orders.py::test_retry_creates_one_order`, substituting a collected node ID. Follow with the affected module or integration target from CI. For unittest, use the project's test module or discovery command.

[pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html) · [FastAPI testing](https://fastapi.tiangolo.com/tutorial/testing/) · [Async tests and lifespan](https://fastapi.tiangolo.com/advanced/async-tests/) · [Dependency overrides](https://fastapi.tiangolo.com/advanced/testing-dependencies/)
