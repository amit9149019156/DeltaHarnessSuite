import json
import sys


def check_output(records):
    problems = []
    if not isinstance(records, list) or not records:
        problems.append("no result records")
        return problems
    for i, rec in enumerate(records):
        if "status" not in rec:
            problems.append(f"record {i} missing status")
        if rec.get("status") == "error" and not rec.get("error"):
            problems.append(f"record {i} error without detail")
    return problems


def main(path):
    with open(path, encoding="utf-8") as fh:
        records = [json.loads(line) for line in fh if line.strip()]
    problems = check_output(records)
    for p in problems:
        print("FAIL", p)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "out/resilient-validator.jsonl"))
