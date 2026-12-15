"""golov: compact git utility for reflog span (python)"""
import sys

def run(args: list[str]) -> int:
    print("golov: reflog-span ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
