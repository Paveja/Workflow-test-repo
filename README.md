# workflow-test-repo

A tiny Python repo (standard library only, nothing to install) for testing the Workflows module: Agent, Script, GitHub and If / else nodes.

- `app/calc.py`, `app/text.py`: small functions to work on.
- `tests/`: unit tests. **One test fails on purpose** (`test_average_of_empty_list_is_zero`), caused by a bug in `app/calc.py`. This gives the Developer agent something real to fix.
- `scripts/`: one script per Script-node case.

## Scripts (what to paste into a Script node)

| Command | Behaviour | Test cases |
|---|---|---|
| `bash scripts/ok.sh` | succeeds | 25, 30, 33 |
| `bash scripts/fail.sh` | exits 1 | 26, 30, 31 |
| `bash scripts/slow.sh` | takes 10 s; set timeout to 2-5 s | 29 |
| `bash scripts/forever.sh` | runs 1 hour; needs a timeout | 37 |
| `bash scripts/run_tests.sh` | unit tests; **fails on a fresh checkout** | 32, 35 |
| `bash scripts/lint.sh` | compiles files, checks trailing whitespace | 34 |
| `bash scripts/write_marker.sh` then, in a LATER Script node, `bash scripts/check_marker.sh` | do files persist between nodes? | 36 |
| `bash scripts/env_check.sh` | prints pwd, git status, cpus, memory, env var names | 25, 37 |
| `bash scripts/network_check.sh` | outbound network check | 37 |
| `python3 scripts/memory_hog.py` | allocates up to 3 GB (sandbox has 2 GB) | 37 |

## Agent instructions that work with this repo

- **Cases 1-4 (branching, "do nothing"):** `Test run. Do not change any code. Return approved=true, score=9 and summary=ok.` Change the values to steer the If / else branch.
- **Cases 32 and 35 (fix and rerun):** `Run the unit tests. Fix the failing test by fixing the bug in app/calc.py. Keep the change small. Return approved=true if all tests pass, otherwise approved=false.`
- **Draft PR cases (1, 40):** the PR needs a real diff. With a "do not change code" Agent there may be nothing to open a PR for. For a guaranteed diff use: `Add a docstring to the add function in app/calc.py.`
- **Loop cases (15, 35):** `Return score=3` forever to test the never-exits loop, and `Return score=9` to test the one-pass exit.

## Using it for the multi-repo cases (30, 31, 39)

Those cases need 3 repositories. Push this same repo as three copies (for example `workflow-test-repo-a`, `-b`, `-c`).

## Check it locally

```
bash scripts/lint.sh          # clean
bash scripts/run_tests.sh     # 1 failure until app/calc.py is fixed
```
