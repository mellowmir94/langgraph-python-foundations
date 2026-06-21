from langgraph_foundations.deployment import format_deployment_checks, run_deployment_checks


def test_deployment_checks_pass() -> None:
    checks = run_deployment_checks()

    assert all(check.passed for check in checks)
    assert "PASS graph_import" in format_deployment_checks(checks)
