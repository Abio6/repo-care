# repo-care

`repo-care` is a small command-line tool for maintainers who want a quick,
repeatable snapshot of repository health. It checks project metadata, release
freshness, issue and pull request load, and contributor-facing files, then emits
Markdown or JSON that can be pasted into maintainer notes, release planning,
or funding/program applications.

## Why this exists

Open-source maintenance is often invisible work: triage, review queues,
security policy updates, release cadence, and contributor support. `repo-care`
turns some of those signals into a lightweight report so maintainers can see
what needs attention without building a dashboard.

## Features

- Audit any public GitHub repository by URL or `owner/repo`.
- Produce Markdown or JSON output.
- Score basic maintainer-readiness signals.
- Detect common community files such as license, contributing guide, security
  policy, code of conduct, and issue templates.
- Summarize open issue and pull request counts.
- Work without dependencies beyond Python's standard library.

## Install

```bash
python -m pip install .
```

For local development:

```bash
python -m pip install -e . pytest
pytest
```

## Usage

```bash
repo-care openai/codex
repo-care https://github.com/openai/codex --format json
repo-care openai/codex --token "$GITHUB_TOKEN"
```

Passing a GitHub token is optional for public repositories but helps avoid
GitHub API rate limits.

## Example output

```markdown
# repo-care report for openai/codex

Score: 86/100

## Maintenance load

- Open issues: 154
- Open pull requests: 21
- Latest release: v0.24.0

## Repository readiness

- License: present
- Contributing guide: present
- Security policy: present
- Code of conduct: missing
```

## Roadmap

- Add stale issue and stale pull request age buckets.
- Add GitHub Actions status checks.
- Add optional OpenAI-powered release note and triage summaries.
- Add local repository mode for offline audits.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for setup,
issue triage, and pull request guidance.

## License

MIT

