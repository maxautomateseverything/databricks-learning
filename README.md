# Databricks Learning

A personal, hands-on learning repository for developing, orchestrating and deploying AI agents using Databricks Free Edition. The aim is to understand the underlying agent execution model as well as Databricks-native development and declarative deployment workflows.

All Python projects use **uv** for dependency and environment management. Each subproject has its own environment and lock file; Conda and manual pip installations are not required.

## Learning objectives

- Connect local Python applications to Databricks-hosted foundation models.
- Understand tool calling, agent execution loops and multi-agent orchestration.
- Develop and test an application locally before deploying it to Databricks Apps.
- Compare Declarative Automation Bundles (DABs) with Agent Bricks CLI deployments.
- Explore LangGraph, managed agent resources, tracing and API-based invocation.
- Build toward repeatable, validated deployments from platform-independent agent blueprints.

## Repository structure

```text
databricks-learning/
├── README.md
├── agent-lab/       # Manual agents, orchestration and bundle deployment
│   └── README.md
└── bricks-agent/    # Databricks Agent Bricks / LangGraph scaffold
    └── README.md
```

| Project | Description | Deployment mechanism |
| --- | --- | --- |
| [agent-lab](agent-lab/README.md) | Build a support agent and a multi-agent orchestrator from scratch, using synthetic IT and policy knowledge. | `databricks bundle` |
| [bricks-agent](bricks-agent/README.md) | Explore a Databricks-generated LangGraph agent, managed resource configuration and native agent runtime. | `agentbricks deploy` |

The projects are independent. Start with `agent-lab` to understand agent fundamentals, then use `bricks-agent` to explore framework abstractions and Databricks-native functionality.

## Technology stack

| Technology | Role |
| --- | --- |
| Python 3.12 | Local development runtime |
| uv | Python versions, isolated environments and dependency locking |
| Databricks SDK / OpenAI SDK | Authenticated model requests and tool-calling interfaces |
| Streamlit | User interface for the manual agent lab |
| LangGraph | Framework used by the Agent Bricks scaffold |
| Databricks CLI | Authentication, resource management and bundle deployment |
| Agent Bricks CLI | Agent scaffolding, local testing and native deployment |
| Databricks Free Edition | Cloud experimentation and hosting |

## Shared setup (macOS)

Install tools once, not separately for each project. Skip anything already installed.

```bash
brew install databricks uv
uv python install 3.12
uv tool install --python 3.12 databricks-agentbricks
```

Verify the tools:

```bash
databricks --version
uv --version
uv python find 3.12
agentbricks --help
```

If the Agent Bricks executable is not found, run `uv tool update-shell` and reopen your terminal.

### Authenticate to Databricks

Sign in to [Databricks Free Edition](https://www.databricks.com/learn/free-edition). Replace the example URL below with your workspace's base URL.

```bash
databricks auth login --host https://YOUR-WORKSPACE-URL --profile FREE
databricks current-user me --profile FREE
agentbricks login --profile FREE
export DATABRICKS_CONFIG_PROFILE=FREE
```

The `FREE` profile identifies the intended learning workspace. The `export` applies to the current terminal session. Re-export it in new terminals when necessary, and verify the active workspace before making cloud changes.

### Work with an existing subproject

From the repository root, enter the relevant directory before running uv commands:

```bash
cd agent-lab
uv sync --locked
```

If the project has not generated `uv.lock` yet, run `uv sync` first. Use `uv run` to execute project commands without activating `.venv` manually. See the subproject README for specific run and deployment instructions.

## Configuration files explained

| File | Purpose |
| --- | --- |
| `pyproject.toml` | Python project metadata, compatible Python versions and dependencies |
| `uv.lock` | Resolved package versions for reproducible installation |
| `.python-version` | Local Python version preference, where present |
| `app.yaml` | How an application starts and receives runtime configuration |
| `databricks.yml` | Bundle configuration, cloud resources and deployment targets |
| `agent.toml` | Agent Bricks configuration and managed resource bindings |

`agent.toml` and `databricks.yml` represent different deployment workflows. Neither replaces Python agent logic, and neither should be confused with `pyproject.toml`.

## Learning roadmap

- [ ] Authenticate the local CLI to Free Edition and query an available model.
- [ ] Build a tool-calling agent and inspect its execution loop.
- [ ] Create specialist agents and a coordinating orchestrator.
- [ ] Test the Streamlit interface locally.
- [ ] Validate, deploy and run the multi-agent app using a bundle.
- [ ] Inspect the Agent Bricks scaffold and `agent.toml`.
- [ ] Test the LangGraph agent locally and invoke its API.
- [ ] Attempt native cloud deployment and inspect logs and traces.
- [ ] Explore independent agent services and app-to-app authentication.
- [ ] Experiment with blueprint-to-code generation and deployment validation.

This is a roadmap, not a claim that these tasks have already been completed.

## Free Edition constraints and security

- Use synthetic data only. Do not upload confidential company or client information.
- Free Edition is a quota-limited learning environment. The documented app limit is three per account, with automatic stops after 24 hours; check current limits before deploying.
- Foundation model availability, tool-calling support and managed agent resource availability depend on the workspace. Native Agent Bricks deployment is a capability to test, not a guaranteed outcome.
- Keep credentials in the local authentication store or approved secret management. Never commit access tokens, `.env` files or virtual environments.
- Commit source code, dependency declarations and lock files. Exclude `.venv/`, `.databricks/`, Python caches and `.DS_Store` using Git ignore rules.
- Review deployment targets and resources before deploying or deleting anything. A bundle validation success is not proof of functional correctness.

## References

- [uv documentation](https://docs.astral.sh/uv/)
- [Databricks Free Edition limitations](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations)
- [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/)
- [Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/)
- [Agent Bricks quickstart](https://docs.databricks.com/aws/en/agents/quickstart)
- [Databricks Apps dependency management](https://docs.databricks.com/aws/en/dev-tools/databricks-apps/dependencies)
- [Databricks app templates](https://github.com/databricks/app-templates)

## Project status

Personal learning and experimentation. Not a production-ready system. The documented file structure reflects the tutorial design; actual scaffold contents and deployment results should be verified in the workspace.
