"""mylife command dispatch. Commands are added as the need arises."""

import sys

from mylife.commands import retirement401k

COMMANDS = {
    "401k": retirement401k.main,
}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in COMMANDS:
        print("usage: mylife <command> [options]")
        print("commands:", ", ".join(sorted(COMMANDS)))
        return 2
    return COMMANDS[argv[0]](argv[1:])


if __name__ == "__main__":
    raise SystemExit(main())
