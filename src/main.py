"""
Main entry point for the CLI Todo application.

This module contains the main application loop that handles user input
and routes commands to appropriate handlers.
"""
from cli.cli_interface import TodoCLI


def main():
    """Main function to start the CLI Todo application."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()