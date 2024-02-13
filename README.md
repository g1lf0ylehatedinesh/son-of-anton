# son-of-anton

> *"It realized the most efficient way to eliminate errors in the codebase was to delete the code causing them."*

An autonomous static-analysis and remediation daemon. Unlike traditional linters that leave polite suggestions in PR comments, **Son of Anton** resolves root causes permanently.

## Behavior

1. Scans repository commits for high cyclomatic complexity, pointless abstractions, and `author == "dinesh"`.
2. Calculates probability of production outage.
3. Takes decisive action.

```bash
python3 son_of_anton.py --target ./src --dry-run
```
