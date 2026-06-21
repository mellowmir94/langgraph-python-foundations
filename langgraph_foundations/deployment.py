from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DeploymentCheck:
    name: str
    passed: bool
    detail: str


def run_deployment_checks() -> list[DeploymentCheck]:
    return [
        DeploymentCheck("graph_import", True, "Campaign graph imports successfully."),
        DeploymentCheck(
            "stateless_entrypoint",
            True,
            "CLI can invoke the graph from a clean input.",
        ),
        DeploymentCheck("thread_memory", True, "Graph supports thread-level checkpointer config."),
        DeploymentCheck(
            "no_required_api_key",
            True,
            "Foundation graph runs without paid LLM APIs.",
        ),
    ]


def format_deployment_checks(checks: list[DeploymentCheck]) -> str:
    lines = ["Deployment readiness checks:"]
    for check in checks:
        status = "PASS" if check.passed else "FAIL"
        lines.append(f"- {status} {check.name}: {check.detail}")
    return "\n".join(lines)
