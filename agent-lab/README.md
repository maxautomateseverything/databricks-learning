# Agent Lab

[← Databricks Learning](../README.md)

A code-first AI agent and multi-agent orchestration project built from scratch using Python, Databricks-hosted foundation models and Streamlit. The goal is to understand what an agent framework does internally before moving to higher-level tooling such as LangGraph and Agent Bricks.

## What the project does

A fictional company support system answers questions about IT issues and company policies using synthetic knowledge. A single support agent demonstrates tool calling, while an orchestrator delegates requests to two specialist agents:

| Agent | Responsibility | Example topics |
| --- | --- | --- |
| Support agent | General knowledge lookup | IT and policies |
| Technical agent | Technical support | VPN, passwords, laptops |
| Policy agent | Company policies | Annual leave, expenses |
| Orchestrator | Route and combine specialist answers | Questions spanning one or both domains |

The specialists and orchestrator are logically distinct, but they run inside one application rather than independently hosted services.

## Architecture

```mermaid
flowchart TD
    U[User] --> UI[Streamlit app]
    UI --> O[Orchestrator agent]
    O --> T[Technical specialist]
    O --> P[Policy specialist]
    T --> TK[Technical knowledge]
    P --> PK[Policy knowledge]
    TK --> T
    PK --> P
    T --> O
    P --> O
    O --> UI
    O -. Model calls .-> M[Databricks foundation model]
    T -. Model calls .-> M
    P -. Model calls .-> M
```

All agents use the shared execution engine. The model proposes tool calls, the Python code executes allowed handlers, and the tool outputs are returned to the model until it produces a final answer or reaches the iteration limit. Tool calls are executed sequentially in this implementation; the diagram does not imply parallel execution.

## Project structure

The following is the intended structure after completing the tutorial. Files may be absent until their respective learning step is complete.

```text
agent-lab/
├── README.md
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
├── test_model.py
├── knowledge.py
├── tools.py
├── engine.py
├── agent.py
├── specialists.py
├── orchestrator.py
├── app.py
├── app.yaml
├── databricks.yml
└── deploy.sh           # Optional automation exercise
```

| File | Responsibility |
| --- | --- |
| `test_model.py` | Check model connectivity with a simple chat completion. |
| `knowledge.py` | Define synthetic knowledge and a lookup function. |
| `tools.py` | Describe functions using model-readable tool schemas. |
| `engine.py` | Run the bounded model/tool execution loop and dispatch handlers. |
| `agent.py` | Define and test the general support agent. |
| `specialists.py` | Define technical and policy agents with scoped knowledge. |
| `orchestrator.py` | Select specialists and synthesise responses. |
| `app.py` | Streamlit interface. |
| `app.yaml` | Configure the cloud application's startup and runtime variables. |
| `databricks.yml` | Declare the bundle, app and model resource binding. |
| `deploy.sh` | Optional script for validation, approval and deployment. |

## 1. Prerequisites

Complete the [shared setup](../README.md#shared-setup-macos), including the `FREE` authentication profile. Run the following commands from `agent-lab/`.

```bash
uv sync --locked
uv run python --version
```

If the lock file does not exist yet, use `uv sync`. For an incomplete project that has not declared its dependencies, use:

```bash
uv add databricks-sdk openai streamlit
```

Do not reinitialise an existing uv project. The local `.venv/` directory is managed automatically; it must not be uploaded or committed.

## 2. Configure authentication and the model

```bash
export DATABRICKS_CONFIG_PROFILE=FREE
databricks current-user me -p FREE
databricks serving-endpoints list -p FREE
```

Select an available chat-completions endpoint that supports function calling. Check the model in AI Playground if needed. Replace the placeholder with the exact endpoint name:

```bash
export MODEL_ENDPOINT="YOUR-ENDPOINT-NAME"
```

These variables apply to the current terminal only. The code uses the Databricks SDK's authenticated OpenAI-compatible serving endpoint client; no manually embedded API key is required.

This lab assumes a traditional foundation model serving endpoint. A Unity Gateway model service may require a different client or resource binding; do not substitute its name blindly.

## 3. Run the lab locally

Complete these steps in order, once the corresponding files exist.

### Model connectivity

```bash
uv run python test_model.py
```

A successful response confirms model access, but does not yet demonstrate tool calling.

### Single-agent execution

```bash
uv run python agent.py
```

Example input: `My VPN is not working. What should I do?`

Expected behaviour: the model requests a knowledge lookup and returns advice grounded in the synthetic data. Inspect the terminal logs to understand tool execution.

### Multi-agent orchestration

```bash
uv run python orchestrator.py
```

| Test prompt | Expected behaviour |
| --- | --- |
| My VPN is not working. | Delegate to the technical agent. |
| How do I claim expenses? | Delegate to the policy agent; report the 30-day deadline. |
| My VPN is not working and I need to claim expenses. | Consult both agents and combine the findings. |
| What is the company's pension contribution? | Acknowledge missing information rather than invent a policy. |

These are test expectations, not guaranteed model outputs. The model's routing choices should be inspected and evaluated.

### Streamlit interface

```bash
uv run streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501). Submit the same prompts through the UI. Press `Ctrl+C` to stop the local server.

At this point, the application runs on your machine; only the model requests run in Databricks.

## 4. Deploy to Databricks using a bundle

### Check configuration

- `databricks.yml`: target `dev`, bundle `multi-agent-support`, app resource key `support_app`, and the correct Free Edition workspace host.
- `app.yaml`: Streamlit startup command and `MODEL_ENDPOINT` referencing the model resource named `foundation-model`.
- App resource: the selected existing serving endpoint with `CAN_QUERY` permission.
- `pyproject.toml` and `uv.lock`: complete dependency declarations and locked versions. Do not include `requirements.txt` if you intend Databricks Apps to use uv; it takes precedence when present.
- Ensure `.venv/`, `.git/`, `.env` and cache files are excluded from synchronization.

The bundle references an existing model endpoint; it does not create or train that model. Cloud application authentication uses its own service identity rather than the local user's `FREE` profile.

### Validate, deploy and run

```bash
export BUNDLE_VAR_model_endpoint="$MODEL_ENDPOINT"
uv sync --locked
databricks bundle validate -t dev -p FREE
```

Review the target and resolved resources before proceeding:

```bash
databricks bundle deploy -t dev -p FREE
databricks bundle run support_app -t dev -p FREE
databricks bundle summary -t dev -p FREE
```

Open the deployed application from the Databricks Apps UI and repeat the local test prompts. `bundle deploy` manages resources and synchronizes source; `bundle run` starts or updates the app runtime. Successful validation is not a guarantee of runtime success.

For later code changes, repeat the validation, deployment and run steps.

### Optional deployment automation

If `deploy.sh` has been created as part of the tutorial, run it after setting `MODEL_ENDPOINT`:

```bash
chmod +x deploy.sh
./deploy.sh
```

The intended script checks dependencies and Python syntax, validates the bundle and prompts for approval before making cloud changes.

## 5. Troubleshooting

| Issue | Check |
| --- | --- |
| Authentication error | Check `DATABRICKS_CONFIG_PROFILE` and `databricks current-user me -p FREE`. Reauthenticate if necessary. |
| Missing `MODEL_ENDPOINT` | Export the variable in the same terminal before using `uv run`. |
| Model or tool-call error | Confirm that the selected endpoint supports chat completions and function calling. |
| Incorrect routing | Inspect the specialist descriptions, system instructions and tool-call logs. |
| Syntax error | Check the `instructions` string in `orchestrator.py` and other recently edited Python files. |
| Bundle variable missing | Set `BUNDLE_VAR_model_endpoint` from the chosen endpoint. |
| Cloud app fails but local app works | Inspect application logs, dependency files, runtime settings and service principal permissions. |
| App limit reached | Review existing apps and remove only obsolete learning deployments. |

## 6. Stop or remove the deployment

To inspect apps:

```bash
databricks apps list -p FREE
```

To stop the tutorial app without deleting it, after confirming its actual deployed name:

```bash
databricks apps stop multi-agent-support -p FREE
```

To delete resources managed by this bundle, ensure the deployment variables are set and explicitly review the target before confirming:

```bash
export BUNDLE_VAR_model_endpoint="$MODEL_ENDPOINT"
databricks bundle destroy -t dev -p FREE
```

**Warning:** Destroy is a destructive operation. It removes bundle-managed resources, not merely local files. Do not run it as part of routine local testing.

## 7. Future exercises

- Add unit tests for tool handlers and automated routing evaluations.
- Replace synthetic dictionaries with governed Unity Catalog data or functions.
- Add MLflow tracing and inspect model and tool executions.
- Introduce LangGraph and compare it with the manually implemented engine.
- Explore independently hosted specialists and authenticated API communication.
- Generate and validate deployment configurations from a structured agent blueprint.

## References

- [Databricks SDK for Python](https://databricks-sdk-py.readthedocs.io/en/latest/)
- [Manage Databricks apps using bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/apps-tutorial)
- [Databricks Apps dependencies](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/dependencies)
- [Streamlit documentation](https://docs.streamlit.io/)
- [Agent Bricks companion project](../bricks-agent/README.md)

Learning project using fictional data. No production readiness or successful deployment is implied by this README.
