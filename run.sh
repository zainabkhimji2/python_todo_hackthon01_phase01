#!/bin/bash
# Run script for Todo CLI Application

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Set PYTHONPATH to include the project root
export PYTHONPATH="$SCRIPT_DIR:$PYTHONPATH"

# Add UV to PATH if available
export PATH="$HOME/.local/bin:$PATH"

# Run the application
python3 "$SCRIPT_DIR/src/main.py"
