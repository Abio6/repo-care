from repocare.models import CommunityFiles, RepoReport
from repocare.render import render_json, render_markdown


def sample_report() -> RepoReport:
    return RepoReport(
        owner="example",
        repo="project",
        description="Example project",
        stars=12,
        forks=4,
        open_issues=5,
        open_pull_requests=2,
        latest_release="v1.0.0",
        default_branch="main",
        archived=False,
        community_files=CommunityFiles(
            license=True,
            contributing=True,
            security=False,
            code_of_conduct=True,
            issue_template=False,
        ),
    )


def test_render_markdown_includes_score_and_suggestions():
    markdown = render_markdown(sample_report())

    assert "# repo-care report for example/project" in markdown
    assert "Score:" in markdown
    assert "Add a security policy" in markdown


def test_render_json_includes_computed_fields():
    payload = render_json(sample_report())

    assert '"full_name": "example/project"' in payload
    assert '"score":' in payload

