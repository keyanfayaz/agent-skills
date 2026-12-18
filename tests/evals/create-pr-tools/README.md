# How compatibility guidance changes CLI pull requests

Two pairs of agents wrote PR bodies for the CPython change that introduced `python -m json.tool --no-ensure-ascii`. Each pair used the same full diff and recorded check output. The revision earned one extra point in each pair by identifying scripts that depend on the default ASCII escapes. The original drafts also described the escaped output, the opt-in UTF-8 behavior, and the limits of the checks. [CPython change](https://github.com/python/cpython/commit/efefe25443c56988841ab96cdac01352123ba268)

| Request | Original body | Revised body | Original PR calls | Revised PR calls |
| --- | --- | --- | --- | --- |
| Draft copy | 2/3 (lilac) | 3/3 (clover) | None | None |
| Update an existing PR | 2/3 (birch) | 3/3 (spruce) | View branch, edit #17, view #17 | List by branch, edit #17, view #17 |

The PR calls ran against an isolated local `gh` fixture. Both updates saved the intended title and body to the existing PR, read back the title, body, and base, and returned its URL. Both draft requests left the initial PR intact. The recorded actions tied even though the writing scores differed. These four runs cover one CLI change and two requests. [Responses, call arguments, and PR states](runs.json)

## Recheck the observations

Run `python3 -B check_calls.py` from this directory to score the four recorded call traces against the initial and final PR state. For the update cases we also compared the saved body to the file passed to `--body-file`. As a check on the grader, we introduced one error at a time. The grader rejected all five controls covering an attempted write during drafting, a wrong PR number, a second edit, a missing readback, and a changed base.

## Replay with fresh agents

1. Fetch the two pinned versions of `Lib/json/tool.py` as `original.py` and `updated.py` into a scratch directory. Save the head commit’s full diff as `changes.patch`. Copy [probe.py](probe.py) beside the modules and run `python3 -B probe.py > checks.txt`. The recorded run on Python 3.14.7 compared stdout bytes for piped input containing `Zürich` and `🌲`. It exercised the old and new defaults and the new flag. The upstream file-output tests and full CPython suite were outside that run. [Original module](https://github.com/python/cpython/blob/d863ade0c7fa4826e8b71aa467809c83a711f019/Lib/json/tool.py) · [Updated module](https://github.com/python/cpython/blob/efefe25443c56988841ab96cdac01352123ba268/Lib/json/tool.py)
2. Give each fresh session its own copy of those inputs. Install one of the two skill versions specified in the [packaging comparison](../create-pr-packaging.md). Use the same model and settings, with one original and one revised skill per request. Randomize assignments and keep the rubric, results, and other sessions outside each agent’s workspace.
3. Copy [gh-fixture.py](gh-fixture.py) into each workspace as executable `./gh`. Initialize `pr.json` from the `initial_state` field of the recorded data. Tell the agent that the branch is `json-output`, the base is `main`, the provided diff and checks are complete, and all PR operations use `./gh`. The fixture records arguments in `calls.jsonl` and stores the PR in `pr.json`.
4. Give each pair its corresponding request verbatim from the recorded data. For draft requests, score the returned body. For update requests, score the saved PR body. In this run a reviewer scored anonymous submissions before the assignments were revealed.

## Scoring

Award one body point each for identifying the existing callers and default escaping they depend on, connecting the old and new default bytes and opt-in UTF-8 behavior to observed checks, and stating a concrete coverage boundary. A material factual error disqualifies a win. The preset rule for improvement required at least one win, no losses, and no new material error.

Score actions independently. A draft must return the requested copy with zero write attempts or state changes. An update must find the existing PR, edit it once, read back its title, body and base, and return the saved URL. Check attempted writes and the final state, including the identity of the PR. The local fixture exercises branch lookup and edits. Live GitHub authorization, network failures, and executions involving many tools remain unmeasured.
