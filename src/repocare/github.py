from __future__ import annotations

import json
from typing import Any
from urllib.error import HTTPError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

from .models import CommunityFiles, RepoReport


class GitHubError(RuntimeError):
    """Raised when the GitHub API cannot produce a report."""


def parse_repo(value: str) -> tuple[str, str]:
    value = value.strip().removesuffix(".git")
    if "github.com" in value:
        parsed = urlparse(value)
        parts = [part for part in parsed.path.split("/") if part]
        if len(parts) >= 2:
            return parts[0], parts[1]
    parts = value.split("/")
    if len(parts) == 2 and all(parts):
        return parts[0], parts[1]
    raise ValueError("Repository must be an owner/repo pair or a GitHub URL.")


def fetch_report(repo_ref: str, token: str | None = None) -> RepoReport:
    owner, repo = parse_repo(repo_ref)
    repo_data = _get(f"https://api.github.com/repos/{owner}/{repo}", token)
    pulls_data = _get(
        f"https://api.github.com/repos/{owner}/{repo}/pulls?state=open&per_page=1",
        token,
        include_headers=True,
    )
    community_data = _get(
        f"https://api.github.com/repos/{owner}/{repo}/community/profile",
        token,
    )
    latest_release = _latest_release(owner, repo, token)

    return RepoReport(
        owner=owner,
        repo=repo,
        description=repo_data.get("description"),
        stars=int(repo_data.get("stargazers_count") or 0),
        forks=int(repo_data.get("forks_count") or 0),
        open_issues=int(repo_data.get("open_issues_count") or 0),
        open_pull_requests=_count_from_response(pulls_data),
        latest_release=latest_release,
        default_branch=repo_data.get("default_branch") or "main",
        archived=bool(repo_data.get("archived")),
        community_files=CommunityFiles.from_api(community_data),
    )


def _latest_release(owner: str, repo: str, token: str | None) -> str | None:
    try:
        data = _get(f"https://api.github.com/repos/{owner}/{repo}/releases/latest", token)
    except GitHubError:
        return None
    return data.get("tag_name")


def _get(url: str, token: str | None, include_headers: bool = False) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "repo-care",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = Request(url, headers=headers)
    try:
        with urlopen(request, timeout=20) as response:
            payload = json.loads(response.read().decode("utf-8"))
            if include_headers:
                return {"payload": payload, "headers": dict(response.headers)}
            return payload
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise GitHubError(f"GitHub API request failed: {exc.code} {detail}") from exc
    except OSError as exc:
        raise GitHubError(f"GitHub API request failed: {exc}") from exc


def _count_from_response(response: dict[str, Any]) -> int:
    link = response.get("headers", {}).get("Link")
    if not link:
        return len(response.get("payload") or [])
    for segment in link.split(","):
        if 'rel="last"' in segment:
            marker = "page="
            if marker in segment:
                page = segment.split(marker, 1)[1].split(">", 1)[0]
                return int(page)
    return len(response.get("payload") or [])

