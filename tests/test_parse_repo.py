import pytest

from repocare.github import parse_repo


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("openai/codex", ("openai", "codex")),
        ("https://github.com/openai/codex", ("openai", "codex")),
        ("https://github.com/openai/codex.git", ("openai", "codex")),
    ],
)
def test_parse_repo(value, expected):
    assert parse_repo(value) == expected


def test_parse_repo_rejects_invalid_input():
    with pytest.raises(ValueError):
        parse_repo("not-a-repo")

