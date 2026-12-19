# Finished At Home (FAM)

## Development workflow

### Branches

- `main` is the stable, production-ready branch.
- `dev` is the integration branch for completed development work.
- Create short-lived feature branches from `dev`, using `feature/<short-description>`.
- Fixes should use `fix/<short-description>` and documentation changes should use `docs/<short-description>`.

### Branch protection

Configure the following repository rules in GitHub (**Settings > Rules > Rulesets**):

- Protect `main` and `dev`.
- Require pull requests before merging; do not allow direct pushes.
- Require at least one approving review and dismiss stale approvals after new commits.
- Require status checks to pass before merging.
- Do not allow force pushes or branch deletion.
- Require conversation resolution before merging.
- Keep an up-to-date base branch policy enabled where available.

Merge feature branches into `dev` through pull requests. Merge `dev` into `main` through a pull request only after the test environment passes.

## Commit conventions

Use [Conventional Commits](https://www.conventionalcommits.org/) format:

```text
<type>(<scope>): <short description>

[optional body]
[optional footer]
```

Common types:

- `feat`: a new feature
- `fix`: a bug fix
- `docs`: documentation only
- `chore`: maintenance or tooling
- `test`: tests or test configuration
- `refactor`: code change that neither fixes a bug nor adds a feature
- `ci`: continuous integration configuration

Keep the description under 72 characters, use the imperative mood, and reference an issue in the footer when applicable (for example, `Refs: #123`).

## Environment configuration

Committed environment files contain non-secret development defaults:

- `config/development.env` for local development.
- `config/test.env` for the automated test environment.

Load the appropriate file without placing secrets in Git:

```text
FAM_ENV=development
```

Test configuration:

```text
FAM_ENV=test
```

Never commit real credentials, API keys, or production secrets. Add machine-specific secret files to `.gitignore` and provide placeholder/example values only.

## Testing

The Python test configuration is in `pyproject.toml`. With a virtual environment active, run:

```bash
python -m pip install pytest
python -m pytest
```
