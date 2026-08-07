#!/usr/bin/env bash

set -euo pipefail

SCRIPT_IS_SOURCED=0
SCRIPT_PATH=""

if [ -n "${BASH_VERSION:-}" ]; then
  SCRIPT_PATH="${BASH_SOURCE[0]}"
  if [ "${BASH_SOURCE[0]}" != "$0" ]; then
    SCRIPT_IS_SOURCED=1
  fi
elif [ -n "${ZSH_VERSION:-}" ]; then
  SCRIPT_PATH="${(%):-%N}"
  case "${ZSH_EVAL_CONTEXT:-}" in
    *:file) SCRIPT_IS_SOURCED=1 ;;
  esac
else
  SCRIPT_PATH="$0"
fi

ROOT_DIR="$(cd "$(dirname "${SCRIPT_PATH}")/.." && pwd)"
VENV_DIR="${ROOT_DIR}/.venv"

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required but was not found in PATH." >&2
  return_or_exit=1
  if [ "${SCRIPT_IS_SOURCED}" -eq 1 ]; then
    return "${return_or_exit}"
  fi
  exit "${return_or_exit}"
fi

echo "Creating virtual environment at ${VENV_DIR}"
python3 -m venv "${VENV_DIR}"

echo "Activating virtual environment"
# shellcheck disable=SC1091
source "${VENV_DIR}/bin/activate"

echo "Upgrading pip"
python -m pip install --upgrade pip

echo "Installing requirements"
python -m pip install -r "${ROOT_DIR}/requirements.txt"

echo
echo "Setup complete."
if [ "${SCRIPT_IS_SOURCED}" -eq 1 ]; then
  echo "Virtual environment is active in the current shell."
else
  echo "Activate the environment with:"
  echo "source ${VENV_DIR}/bin/activate"
fi
