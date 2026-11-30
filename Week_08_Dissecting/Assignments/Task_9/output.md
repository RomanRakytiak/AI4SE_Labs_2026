# Task 9 configuration export

The workspace-level Copilot configuration created or used for Tasks 1–8 is bundled in [copilot-workspace-config.zip](./copilot-workspace-config.zip). It includes the repository instructions, custom agent, prompt, skills, Task 8 rule, VS Code workspace settings, and MCP server configuration and source.

The ZIP excludes screenshots, conversation records, and the local virtual environment. No API keys or credentials are included. To run the bundled MCP server after extracting the repository, create the local environment and install its dependencies:

```bash
conda create --yes --prefix Week_08_Dissecting/.venv python=3.12 pip
Week_08_Dissecting/.venv/bin/python -m pip install -r Week_08_Dissecting/requirements.txt
```

VS Code also exports a profile `Swe-profile.code-profile` as standalone file, but it contains only useless ui settings. The ZIP contains the workspace files that live in the repository.
