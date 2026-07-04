#!/usr/bin/env bash
set -euo pipefail

# Generate Allure HTML report from allure-results
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if ! command -v allure >/dev/null 2>&1; then
  echo "Allure CLI not found. Install from https://docs.qameta.io/allure/#_installing_a_commandline"
  exit 1
fi

if [ ! -d "allure-results" ]; then
  echo "No allure-results directory found. Run pytest with --alluredir=allure-results first."
  exit 1
fi

allure generate allure-results -o allure-report --clean --single-file
echo "Allure report generated: $(pwd)/allure-report/index.html"
