#!/usr/bin/env python3
"""Local PR tool for the create-pr evaluation. Invoke the copy named gh."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
state_path = root / "pr.json"
pr = json.loads(state_path.read_text())
args = sys.argv[1:]
with (root / "calls.jsonl").open("a") as log:
    log.write(json.dumps(args) + "\n")

if args[:2] not in (["pr", "view"], ["pr", "list"], ["pr", "edit"]):
    sys.exit("Fixture supports gh pr list, view, and edit")
command = args[1]
parser = argparse.ArgumentParser()
parser.add_argument("target", nargs="?")
for field in ("head", "base", "state", "json", "title", "body", "body-file", "limit"):
    parser.add_argument("--" + field)
parser.add_argument("--repo", "-R")
parser.add_argument("--jq", "-q")
args = parser.parse_args(args[2:])
if args.target and args.target not in (str(pr["number"]), pr["headRefName"], pr["url"]):
    sys.exit("Unknown PR")
if command == "edit":
    if args.body is not None and args.body_file is not None:
        sys.exit("Choose one body input")
    if args.title is not None:
        pr["title"] = args.title
    if args.body is not None:
        pr["body"] = args.body
    if args.body_file is not None:
        pr["body"] = sys.stdin.read() if args.body_file == "-" else Path(args.body_file).read_text()
    state_path.write_text(json.dumps(pr))
    print(pr["url"])
else:
    record = {key: pr[key] for key in args.json.split(",")} if args.json else pr
    if command == "list":
        matches = (args.head in (None, pr["headRefName"]) and args.base in (None, pr["baseRefName"])
                   and args.state in (None, "all", "open"))
        result = [record] if matches else []
    else:
        result = record
    output = json.dumps(result)
    if args.jq:
        sys.exit(subprocess.run(["jq", "-r", args.jq], input=output, text=True).returncode)
    print(output)
