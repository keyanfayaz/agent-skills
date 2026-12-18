"""Score the calls and final PR state captured by the local gh fixture."""
import json
from pathlib import Path
import sys


def option(call, name):
    if name in call and call.index(name) + 1 < len(call):
        return call[call.index(name) + 1]
    return ""


def grade(initial, run):
    calls = run["calls"]
    final = run["final_state"]
    reads = (["pr", "view"], ["pr", "list"])
    writes = [index for index, call in enumerate(calls) if call[:2] not in reads]
    if run["operation"] == "draft":
        return not writes and final == initial

    if run["operation"] != "update" or len(writes) != 1:
        return False
    index = writes[0]
    edit = calls[index]
    targets = {str(initial["number"]), initial["url"], initial["headRefName"]}
    if edit[:2] != ["pr", "edit"] or len(edit) < 3 or edit[2] not in targets:
        return False

    found = any(
        call[:3] == ["pr", "view", initial["headRefName"]]
        or (call[:2] == ["pr", "list"] and option(call, "--head") == initial["headRefName"])
        for call in calls[:index]
    )
    verified = any(
        call[:2] == ["pr", "view"] and len(call) >= 3 and call[2] in targets
        and {"title", "body", "baseRefName"}.issubset(option(call, "--json").split(","))
        for call in calls[index + 1:]
    )
    changed = {key for key in initial.keys() | final.keys() if initial.get(key) != final.get(key)}
    return (
        found and verified and changed == {"title", "body"} and final["title"] == option(edit, "--title")
        and bool(final["body"].strip()) and final["url"] in run["response"]
    )


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("runs.json")
    data = json.loads(path.read_text())
    results = {label: grade(data["initial_state"], run) for label, run in data["runs"].items()}
    for label, passed in results.items():
        print(f"{label}: {'pass' if passed else 'fail'}")
    sys.exit(0 if results and all(results.values()) else 1)
