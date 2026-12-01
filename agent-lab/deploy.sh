#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")"

export DATABRICKS_CONFIG_PROFILE=FREE

: "${MODEL_ENDPOINT:?Set MODEL_ENDPOINT before deploying}"

export BUNDLE_VAR_model_endpoint="$MODEL_ENDPOINT"

echo "Checking dependencies..."
uv sync --locked

echo "Checking Python syntax..."
uv run python -m py_compile \
    knowledge.py \
    tools.py \
    engine.py \
    agent.py \
    specialist.py \
    orchestrator.py \
    app.py

echo "Validating deployment bundle..."
databricks bundle validate -t dev -p FREE

echo "Deployment target: FREE / dev"

read -r -p "Proceed with deployment? [y/N] " answer

if [[ "$answer" != "y" && "$answer" != "Y" ]]; then
    echo "Deployment cancelled."
    exit 0
fi

echo "Deploying resources..."
databricks bundle deploy -t dev -p FREE

echo "Deploying application..."
databricks bundle run support_app -t dev -p FREE

echo "Deployment complete."
databricks bundle summary -t dev -p FREE
