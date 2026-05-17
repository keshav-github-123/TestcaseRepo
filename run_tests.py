#!/usr/bin/env python3
"""
Test runner script for executing Behave tests
"""
import sys
import subprocess


def main():
    """Run behave tests with optional arguments"""
    # Default test execution with pretty format
    cmd = ["behave", "--format=pretty", "--no-capture"]

    # Add any additional arguments passed to this script
    if len(sys.argv) > 1:
        cmd.extend(sys.argv[1:])

    print(f"Executing: {' '.join(cmd)}\n")
    result = subprocess.run(cmd)
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
