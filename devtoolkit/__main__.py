# -*- coding: utf-8 -*-
"""
DevToolKit-CLI - Lightweight Terminal AI-Powered Developer Toolkit
Zero external dependencies, pure Python standard library.
"""

import sys
import os

# Ensure the package root is in path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from devtoolkit.ui.app import DevToolkitApp


def main():
    """Main entry point for DevToolKit-CLI."""
    try:
        app = DevToolkitApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\033[90m👋 Thanks for using DevToolKit-CLI! Goodbye!\033[0m")
        sys.exit(0)
    except Exception as e:
        print(f"\033[91m❌ Error: {e}\033[0m", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
