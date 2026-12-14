# Git troubleshooting

## Undo the last Git commit

Before changing commit history, inspect the working tree with `git status` and review the latest commit with `git log -1 --oneline`. If the commit has already been pushed or shared, prefer `git revert HEAD`; this creates a new commit that reverses the earlier change without rewriting shared history.

If the commit is only local and has not been shared, `git reset --soft HEAD~1` removes the commit but keeps its changes staged. Use `git reset --mixed HEAD~1` to keep the changes in the working tree but unstage them. Avoid `git reset --hard` unless you intentionally want to discard local changes, because it can permanently remove uncommitted work.

## Git push is rejected

Run `git status` and `git fetch` to inspect the remote changes. If the remote branch contains commits you do not have, integrate them before pushing. Use a normal pull or rebase according to the team's workflow, resolve conflicts carefully, run tests, and then push.
