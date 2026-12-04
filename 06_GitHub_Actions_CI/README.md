# 6. GitHub Actions: test code automatically

## The simple idea
Continuous Integration (CI) means checking code automatically when changes are pushed or a pull request is opened.

## Run tests on your computer first
```bash
python -m pip install -r requirements.txt
python -m unittest
```
Expected result: tests pass.

## Put the project on GitHub
Create a repository, then push these files. GitHub Actions automatically reads workflow files inside `.github/workflows/`.

## What the workflow does
1. Starts an Ubuntu virtual machine.
2. Checks out your repository.
3. Installs Python.
4. Installs project requirements.
5. Runs the tests.

After pushing, open the repository's **Actions** tab to see the run and its green check or error.

A failing test means the workflow caught a problem; read the log, fix the code, commit and push again.
