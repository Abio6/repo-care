from __future__ import annotations

import json
from dataclasses import asdict

from .models import RepoReport


def render_markdown(report: RepoReport) -> str:
    files = report.community_files
    latest_release = report.latest_release or "none found"
    return "\n".join(
        [
            f"# repo-care report for {report.full_name}",
            "",
            f"Score: {report.score}/100",
            "",
            "## Maintenance load",
            "",
            f"- Open issues: {report.open_issues}",
            f"- Open pull requests: {report.open_pull_requests}",
            f"- Latest release: {latest_release}",
            f"- Default branch: {report.default_branch}",
            f"- Archived: {_yes_no(report.archived)}",
            "",
            "## Repository readiness",
            "",
            f"- License: {_present(files.license)}",
            f"- Contributing guide: {_present(files.contributing)}",
            f"- Security policy: {_present(files.security)}",
            f"- Code of conduct: {_present(files.code_of_conduct)}",
            f"- Issue template: {_present(files.issue_template)}",
            "",
            "## Suggested next steps",
            "",
            *_suggestions(report),
            "",
        ]
    )


def render_json(report: RepoReport) -> str:
    payload = asdict(report)
    payload["full_name"] = report.full_name
    payload["score"] = report.score
    return json.dumps(payload, indent=2, sort_keys=True)


def _present(value: bool) -> str:
    return "present" if value else "missing"


def _yes_no(value: bool) -> str:
    return "yes" if value else "no"


def _suggestions(report: RepoReport) -> list[str]:
    suggestions: list[str] = []
    files = report.community_files
    if not files.license:
        suggestions.append("- Add a license so users know how they can use the project.")
    if not files.contributing:
        suggestions.append("- Add a contributing guide to reduce maintainer back-and-forth.")
    if not files.security:
        suggestions.append("- Add a security policy for private vulnerability reports.")
    if not files.issue_template:
        suggestions.append("- Add issue templates to make triage faster.")
    if not report.latest_release:
        suggestions.append("- Create tagged releases so users can track stable versions.")
    if report.open_pull_requests > 20:
        suggestions.append("- Review old pull requests and document merge expectations.")
    if not suggestions:
        suggestions.append("- Repository basics look healthy; focus on sustained triage and releases.")
    return suggestions

