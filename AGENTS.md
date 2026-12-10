# Team Wolves · COE025 Project 4

When the user supplies a task number or role, read the corresponding brief before editing. The team labels M1–M5 map directly to 01–05, so a prompt such as “I am M3. Read AGENTS.md and start.” is sufficient.
Use this file, the linked task, and its prerequisites as the source of onboarding.
Read the current repository state and preserve unrelated edits.

| Task | Brief | Branch | Ownership |
| --- | --- | --- | --- |
| 01 (A) | [Forward translation and metrics](docs/tasks/01-forward-evaluation.md) | task/01-forward-evaluation | Required |
| 02 (B) | [Data and held-out split](docs/tasks/02-data-and-reverse.md) | task/02-data-and-reverse | Data, reverse direction, and adapter |
| 03 (C) | [Judging and bilingual calibration](docs/tasks/03-judging.md) | task/03-judging | Three-round judge, human review, council, and Jev |
| 04 (D) | [Error analysis and fact preservation](docs/tasks/04-error-analysis.md) | task/04-error-analysis | Errors, facts graph, and cross-group test |
| 05 (E) | [Final report and presentation](docs/tasks/05-presentation.md) | task/05-presentation | Report, slides, and contextual subtitles |

1. Stay in this clone for planning and task lookup. Read the task brief, the [requirements](docs/requirements/course-brief.md), and the [experiment contract](docs/contracts/experiment.md), and [expanded experiment matrix](docs/expanded-experiments.md). Run `python3 scripts/check_repo.py --task NN` here with the assigned two-digit number.
2. Follow the [submission workflow](docs/submission-workflow.md) to open a separate clone of the submission repository. All task code, evidence, commits, pushes and PRs go in that clone. Verify the contributor's GitHub commit identity and check the remotes before writing.
3. In the submission clone, use the branch listed for your task. Work within the task's paths. Ask the maintainer before editing shared files. Use the checked-in fixture while waiting for external inputs. Report which genuine experiments are blocked.
4. Record commands, settings, evidence and blockers in the task's results README. Label synthetic and preliminary evidence. Keep credentials and restricted evaluation data out of Git.
5. Run the offline checks in the submission clone and any task-specific tests. Review the diff, group coherent work into as few commits as practical, and have the member push and open one PR from their own account. Leave merge to the maintainer after review.
