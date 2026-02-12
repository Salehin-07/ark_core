# Contributing to ArkBot

First off, thank you for considering contributing! Projects like this thrive on community feedback and improvements.

## ⚙️ Project Architecture
To keep the agent organized, we follow a modular structure. Please ensure your changes respect this layout:
- **`main.py`**: The core logic of the agent.
- **`tools.py`**: Where all external capabilities (Web search, File I/O) live.
- **`prompts.py`**: The "brain" instructions. Be careful here—safety is our priority.
- **`models.py`**: Pydantic models for structured responses.
- **`run.py`**: The entry point for execution.

---

## 🚀 How Can I Contribute?

### 1. Reporting Bugs
- Check the **Issues** tab to see if the bug has already been reported.
- If not, open a new issue. Include your OS, Python version, and a clear description of the "unexpected behavior."

### 2. Suggesting Enhancements
- If you have an idea for a new tool (e.g., a new API integration), please open an issue first to discuss the safety implications.

### 3. Pull Requests (PRs)
1. **Fork** the repository.
2. **Create a branch** for your feature (`git checkout -b feature/amazing-new-tool`).
3. **Commit** your changes (`git commit -m 'Add Google Calendar tool'`).
4. **Push** to the branch (`git push origin feature/amazing-new-tool`).
5. **Open a Pull Request**.

---

## 🛡️ Safety Guidelines
Since this agent can run autonomous commands and manage files:
- **Root Directory Lock**: Any tool dealing with the file system **must** respect the assigned root directory. Never allow the agent to use `../` to escape the sandbox.
- **Command Execution**: Any new shell-based tools must be "read-only" or require explicit user confirmation unless otherwise specified.
- **Sensitive Info**: Never hardcode API keys. Use environment variables.

## 🛠️ Development Setup
1. Clone your fork.
2. Install dependencies: `uv sync`.
3. Set up your `.env` file for search and LLM keys and follow .env.example
4. Run tests (if applicable) before submitting.

---

## 📜 Code of Conduct
Please be respectful and kind to others in the community. We're all here to learn and build cool stuff together!
