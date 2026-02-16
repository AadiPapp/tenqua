import argparse
import os
import sys

# Add src to path so we can import modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.core.agent import TenquaAgent

def main():
    parser = argparse.ArgumentParser(description="Tenqua: The Open AI Agent Framework")
    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # 'list' command
    subparsers.add_parser('list', help='List available skills')

    # 'run' command
    run_parser = subparsers.add_parser('run', help='Run a skill')
    run_parser.add_argument('skill_query', type=str, help='Name or description of skill to run')
    run_parser.add_argument('extra_args', nargs=argparse.REMAINDER, help='Arguments for the skill script')

    args = parser.parse_args()
    
    # Initialize Agent
    # Assuming we are running from bin/ or root, finding root is relative
    # If run from Tenqua/src/cli.py, root is ../
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    agent = TenquaAgent(root_dir)

    if args.command == 'list':
        agent.list_capabilities()
    elif args.command == 'run':
        agent.run(args.skill_query, args.extra_args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
