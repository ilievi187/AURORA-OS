import argparse
import json
from pathlib import Path
from .engine import Engine


def main():
    parser = argparse.ArgumentParser(description="AURORA OS experimental evolution engine")
    parser.add_argument('--state', default='~/.local/state/aurora-os')
    subs = parser.add_subparsers(dest='command', required=True)
    subs.add_parser('observe')
    propose = subs.add_parser('propose')
    propose.add_argument('--changes', default='{}', help='JSON object')
    propose.add_argument('--out', required=True)
    apply = subs.add_parser('apply')
    apply.add_argument('plan')
    apply.add_argument('--approve', required=True)
    rollback = subs.add_parser('rollback')
    rollback.add_argument('plan_id')
    args = parser.parse_args()
    engine = Engine(args.state)
    if args.command == 'observe':
        result = engine.observe()
    elif args.command == 'propose':
        result = engine.propose(json.loads(args.changes))
        with Path(args.out).open('x') as file:
            json.dump(result, file, indent=2)
    elif args.command == 'apply':
        result = engine.apply(json.loads(Path(args.plan).read_text()), args.approve)
    else:
        result = engine.rollback(args.plan_id)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
