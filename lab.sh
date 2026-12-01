#!/usr/bin/env bash

export PATH="/usr/local/bin:$PATH"
export CHECKOV_MAX_WORKERS=2

if [ -f "$HOME/cssr/.venv/bin/activate" ]; then
    source "$HOME/cssr/.venv/bin/activate"
fi
