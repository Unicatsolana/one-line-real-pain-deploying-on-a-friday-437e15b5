# Test results

Command:

```bash
python3 main.py /tmp/deploy-friday-test
cat /tmp/deploy-friday-test/entry.txt
```

Output `entry.txt`:

```
Friday deploy diary: 4:58 confidence, 5:04 rollback, 2 a.m. Slack asking if the rollback needs a rollback.
```

Checks:

- Exit code: 0
- `entry.txt` content matches the tournament winner in CANDIDATES.md exactly: yes
- Character count: 106 (limit 1–140): pass
- Line count: 1: pass
- `main.py` asserts `1 <= len(LINE) <= 140` and no embedded newline before writing
