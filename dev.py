#!/usr/bin/env python3
"""
Development utility script for robyn-docker project.
Run with: uv run python dev.py [command]
"""

import sys
import subprocess
import os


def run_cmd(cmd: list[str]) -> int:
    """Run a command and return its exit code."""
    print(f"Running: {' '.join(cmd)}")
    return subprocess.run(cmd).returncode


def main():
    if len(sys.argv) < 2:
        print("""
Usage: uv run python dev.py [command]

Available commands:
  start    - Start the Robyn application locally
  docker   - Build and run with Docker
  clean    - Clean up Python cache files
  test     - Run basic import test
  help     - Show this help message

Examples:
  uv run python dev.py start
  uv run python dev.py docker
        """)
        return 1

    command = sys.argv[1].lower()

    if command == "start":
        return run_cmd(["uv", "run", "python", "app.py"])
    
    elif command == "docker":
        # Build and run Docker container
        if run_cmd(["docker", "build", "-t", "robyn-docker", "."]) != 0:
            return 1
        return run_cmd(["docker", "run", "-p", "8080:8080", "robyn-docker"])
    
    elif command == "clean":
        print("Cleaning Python cache files...")
        for root, dirs, files in os.walk("."):
            # Remove __pycache__ directories
            if "__pycache__" in dirs:
                pycache_path = os.path.join(root, "__pycache__")
                print(f"Removing {pycache_path}")
                run_cmd(["rm", "-rf", pycache_path])
            # Remove .pyc files
            for file in files:
                if file.endswith(".pyc"):
                    pyc_path = os.path.join(root, file)
                    print(f"Removing {pyc_path}")
                    os.remove(pyc_path)
        print("✅ Cache cleanup complete")
        return 0
    
    elif command == "test":
        return run_cmd(["uv", "run", "python", "-c", 
                       "from robyn import Robyn; print('✅ All imports successful')"])
    
    elif command == "help":
        main()  # Show help
        return 0
    
    else:
        print(f"Unknown command: {command}")
        main()  # Show help
        return 1


if __name__ == "__main__":
    sys.exit(main())