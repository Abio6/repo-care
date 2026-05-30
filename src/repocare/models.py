from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class CommunityFiles:
    license: bool
    contributing: bool
    security: bool
    code_of_conduct: bool
    issue_template: bool

    @classmethod
    def from_api(cls, payload: dict[str, Any]) -> "CommunityFiles":
        files = payload.get("files") or {}
        return cls(
            license=files.get("license") is not None,
            contributing=files.get("contributing") is not None,
            security=files.get("security") is not None,
            code_of_conduct=files.get("code_of_conduct") is not None,
            issue_template=files.get("issue_template") is not None,
        )


@dataclass(frozen=True)
class RepoReport:
    owner: str
    repo: str
    description: str | None
    stars: int
    forks: int
    open_issues: int
    open_pull_requests: int
    latest_release: str | None
    default_branch: str
    archived: bool
    community_files: CommunityFiles

    @property
    def full_name(self) -> str:
        return f"{self.owner}/{self.repo}"

    @property
    def score(self) -> int:
        score = 25
        if self.description:
            score += 5
        if self.stars >= 10:
            score += 5
        if self.forks >= 3:
            score += 5
        if self.latest_release:
            score += 15
        if not self.archived:
            score += 10
        files = self.community_files
        score += sum(
            [
                files.license,
                files.contributing,
                files.security,
                files.code_of_conduct,
                files.issue_template,
            ]
        ) * 7
        return min(score, 100)

