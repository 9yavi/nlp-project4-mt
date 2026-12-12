# Team work and submission

| Repository | Purpose |
| --- | --- |
| [nlp-project4-mt](https://github.com/9yavi/nlp-project4-mt) | Team task index, briefs, and experimental contracts |
| [nlp-project4-submission](https://github.com/9yavi/nlp-project4-submission) | Code, tests, shareable results, and each member's commit and PR history |

The two repositories have independent Git histories. The maintainer grants team members access to both and shares the submission repository with the instructor when ready.

## Start an assigned task

1. Clone the team repository, open it in the coding agent, and say “I am M3. Read AGENTS.md and start.” Replace M3 with your assigned role (M1–M5).
2. The agent reads the brief here and then opens a sibling clone of the submission repository. Clone it if it is missing. If it already exists, verify its origin and run `git status -sb` before changes. Preserve existing task work.

   ```sh
   git clone https://github.com/9yavi/nlp-project4-submission.git
   cd nlp-project4-submission
   git remote get-url origin
   git fetch origin
   ```

   Run the clone command from the parent of the team clone. From the submission clone, use the branch in the task index. For a new Task 03 branch, run `git switch --no-track -c task/03-judging origin/main`. Reuse the member's branch if one already exists locally or on origin.
3. Verify `git var GIT_AUTHOR_IDENT` locally before committing. Use the member's name and a verified address on their GitHub account or their exact GitHub-provided no-reply address. If configuration differs, set `user.name` and `user.email` with `git config --local` using details supplied by the member. Keep personal addresses out of PR descriptions and logs copied into the repo. Confirm the active GitHub account in GitHub Desktop, the browser, or `gh auth status` if using GitHub CLI.
4. Implement the task in the submission clone. Run `python3 -m unittest discover -s tests -p 'test_*.py'` there and record any task-specific command. Make task test subdirectories discoverable by adding an empty `__init__.py`, or document an explicit discovery command. For the translation validator, call `python3 ../nlp-project4-mt/scripts/check_repo.py --translations PATH` from the submission clone when using sibling directories.
5. Review and commit the task's own files and results. From the member's active session, push the branch with `git push -u origin HEAD` and open a PR against submission `main`. Include a short description of the member's own work and links or paths for actual evidence. Verify that both the PR author and the displayed commit author show the member's GitHub account. If either is wrong, pause and resolve the identity with the member before asking for merge.

## Review and merge

- Maintainer checks the changed paths, commit attribution, run provenance, and task acceptance evidence. Include local check output if GitHub-hosted checks cannot run.
- In the submission repo, use **Create a merge commit** to keep the original commits intact. Keep each follow-up experiment separate from merged work. Use one focused PR per task or follow-up. If the merge-commit option is unavailable, resolve repository settings before merging.
- Before handing the repository to the instructor, inspect the commit list on submission `main` and verify each contributor's authored commits. Update the submission repository's `CONTRIBUTIONS.md` with the verified PR links and include the final run summaries, presentation material, and reproduction instructions. Use `SUBMISSION.md` to verify the package from a clean clone.
