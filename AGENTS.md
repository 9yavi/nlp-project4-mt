# Team Wolves · COE025 Project 4

When the user supplies a task number, read the corresponding brief before editing.
Use this file, the linked task, and its prerequisites as the source of onboarding.
Read the current repository state and preserve unrelated edits.

| Task | Brief | Branch | Ownership |
| --- | --- | --- | --- |
| 01 (A) | [Forward experiment and evaluation](docs/tasks/01-forward-evaluation.md) | task/01-forward-evaluation | Required |
| 02 (B) | [Reverse experiment and adapter](docs/tasks/02-reverse-adapter.md) | task/02-reverse-adapter | Bonus |
| 03 (C) | [Judge council](docs/tasks/03-judge-council.md) | task/03-judge-council | Bonus |
| 04 (D) | [Facts and exchange](docs/tasks/04-facts-exchange.md) | task/04-facts-exchange | Bonus |
| 05 (E) | [Subtitles and reveal](docs/tasks/05-subtitles.md) | task/05-subtitles | Bonus |

1. Run `git status -sb`. Create the listed branch from up-to-date `main` if it does not exist. If the branch exists, reuse it. Preserve work already in progress.
2. Read the [requirements](docs/requirements/course-brief.md) and [shared contracts](docs/contracts/experiment.md). Run `python3 scripts/check_repo.py --task NN` with your task's two-digit number.
3. Work within the paths listed in the task. Raise shared contract changes with the maintainer before editing shared files. Use the offline fixture to get to your first check while external inputs are pending.
4. Record run commands, reproducibility settings, evidence and blockers in your task's results README. Label synthetic and preliminary evidence explicitly. Keep credentials and evaluations with restricted redistribution out of Git.
5. Run `python3 -m unittest discover -s tests -p 'test_*.py'` and the checks added for your task. Review the diff, group coherent work into as few commits as practical, and open one PR targeting `main`. Include acceptance evidence and unresolved items. Leave merge to the maintainer after review.

A missing model, provider account, reviewer, or exchange partner blocks the corresponding real experiment. Document the missing dependency and complete the runnable parts. Every reported empirical result requires actual evidence.
