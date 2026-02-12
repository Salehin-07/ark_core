# 🤖 ARK_CORE v1.0

<div align="center">

```
    ▞▚ ARK_CORE v1.0
    ▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔
    ❯ AUTHOR: SALEHIN
    ❯ GITHUB: https://github.com/Salehin-07
    ❯ PORTFOLIO: https://mdsalehin.netlify.app
    ❯ STATUS: READY_TO_BUILD
    ❯ ACCESS: UNRESTRICTED
    ___________________________________
```

**An autonomous AI agent with web search capabilities and sandboxed file system access**  
**Available as both CLI and Web Interface**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Architecture](#-architecture) • [Safety](#-safety) • [License](#-license)

</div>

---

## 📋 Overview

ARK_CORE is a modular AI agent built with LangChain that can autonomously execute commands, search the web, and manage files within a secure sandbox environment. The agent is designed with safety as a top priority, restricting file system access to a designated root directory.

**NEW**: Now available with a modern web interface powered by Chainlit! 🚀

## ✨ Features

- 🔍 **Web Search Integration** - Uses DuckDuckGo for autonomous web searches
- 📁 **Sandboxed File System** - Secure file operations within a designated root directory
- ⚡ **Autonomous Command Execution** - Capable of running commands independently
- 🏗️ **Modular Architecture** - Clean separation of concerns across multiple modules
- 🛡️ **Safety First** - Built-in safety mechanisms to prevent unauthorized access
- 💬 **Dual Interface** - Choose between CLI or Web UI
- 🌐 **Chainlit Web UI** - Modern, responsive chat interface with session management
- 🔄 **Streaming Responses** - Real-time agent responses in web interface
- 💾 **Persistent Memory** - Conversation history maintained across sessions

## 🏗️ Architecture

The project follows a modular design pattern:

```
ark/
├── main.py           # Core agent implementation
├── tools.py          # Tool definitions and implementations
├── prompts.py        # System prompts and agent instructions
├── models.py         # Pydantic response models
├── cli.py            # CLI interface 
├── app.py            # Chainlit web interface
└── pyproject.toml    # Project dependencies and configuration
```

### Module Descriptions

| Module | Purpose |
|--------|---------|
| `main.py` | Contains the main agent logic and orchestration |
| `tools.py` | Defines available tools (web search, file operations, etc.) |
| `prompts.py` | Houses system prompts that guide agent behavior |
| `models.py` | Pydantic models for structured responses and validation |
| `cli.py` | Interactive shell interface for command-line interaction |
| `app.py` | Chainlit web application for browser-based interaction |

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip or [uv](https://github.com/astral-sh/uv) (recommended)

### Option 1: Using UV (Recommended)

UV is a fast Python package installer and resolver. It's the recommended way to run ARK_CORE.

```bash
# Install uv if you haven't already
pip install uv

# Clone the repository
git clone https://github.com/Salehin-07/ark_core
cd ark

# Copy and configure environment variables
cp .env.example .env
# Edit .env with your API keys and model preferences

# Run the agent (uv will automatically install dependencies)
# CLI version:
uv run cli.py

# Web version:
uv run chainlit run app.py --port 8000
```

### Option 2: Using pip

If you prefer using pip or don't have uv installed:

```bash
# Clone the repository
git clone https://github.com/Salehin-07/ark_core
cd ark

# Copy and configure environment variables
cp .env.example .env
# Edit .env with your API keys and model preferences

# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies from pyproject.toml
pip install .

# Or install in development mode
pip install -e .

# Run the agent
# CLI version:
python cli.py

# Web version:
chainlit run app.py --port 8000
```

### Installing from pyproject.toml

The `pyproject.toml` file contains all necessary dependencies including Chainlit. Both uv and pip will automatically read this file and install the required packages.

## 💻 Usage

### Prerequisites

Before running the agent, ensure you have:

1. ✅ Created your `.env` file from `.env.example`
2. ✅ Added your API key for your chosen provider
3. ✅ Configured the model name and provider

**⚠️ Important**: The agent will not run without a properly configured `.env` file!

### Starting the Agent

#### CLI Interface

```bash
# Using uv (recommended)
uv run cli.py

# Or using Python directly (after pip install)
python cli.py
```

Once started, you'll see the ARK shell:

```
 ● ARK ONLINE
 
 ● TYPE 'EXIT' TO QUIT
 
ARK-SH ❯ 
```

#### Web Interface

```bash
# Using uv (recommended)
uv run chainlit run app.py --port 8000

# Or using Python directly (after pip install)
chainlit run app.py --port 8000

# For programmatic start:
python app.py
```

Then open your browser and navigate to:
```
http://localhost:8000
```

**💡 Pro Tip**: Use `Shift+Enter` for new lines in the chat interface, `Enter` to send messages.

### Web Interface Features

- 🎨 **Modern Chat UI** - Clean, responsive interface
- 💬 **Multiple Conversations** - Start new chats with the "New Chat" button
- 📝 **Message History** - Each conversation maintains its own history
- 🔄 **Real-time Streaming** - See agent responses as they're generated
- 📱 **Mobile Friendly** - Works seamlessly on all devices

### Example Commands

#### CLI:
```bash
ARK-SH ❯ Hello. what's the name of the president of morocco.

# Agent will search and respond:
Morocco does not have a president as head of state; it is a 
constitutional monarchy led by King Mohammed VI
```

#### Web UI:
Simply type your question in the chat box and press Enter or click send!

### Exiting the Agent

**CLI**: Type `exit`,`quit` or use `Ctrl+C`

**Web UI**: Close the browser tab or stop the server with `Ctrl+C` in terminal

## 🌐 Deployment Options

### Local Development
```bash
uv run chainlit run app.py --port 8000
```

### Remote Server (e.g., Google Cloud)

```bash
# Bind to all interfaces for remote access
uv run chainlit run app.py --host 0.0.0.0 --port 8000

# Don't forget to configure firewall rules!
# Example for Google Cloud:
gcloud compute firewall-rules create allow-ark \
  --allow tcp:8000 \
  --source-ranges 0.0.0.0/0 \
  --description "Allow ARK web access"
```

### SSH Port Forwarding (Recommended for Development)
```bash
# From your local machine:
ssh -L 8000:localhost:8000 user@remote-server

# Then access http://localhost:8000 on your local browser
```

## 🛡️ Safety Features

ARK_CORE is built with multiple safety layers:

1. **Sandboxed File System**: All file operations are restricted to a designated root directory
2. **Command Validation**: Commands are validated before execution
3. **Structured Responses**: Pydantic models ensure consistent and validated outputs
4. **Access Control**: Unrestricted access mode can be toggled based on use case
5. **Session Isolation**: Web interface maintains separate conversation contexts
6. **Persistent Memory**: SQLite-based checkpointing for conversation history

### Configuring the Sandbox

The sandbox root directory can be configured in your environment or through the agent's configuration. By default, the agent operates within its designated workspace.

## 📦 Dependencies

Core dependencies include:

- **LangChain** - Agent framework
- **LangGraph** - State graph for agent orchestration
- **Chainlit** - Web interface framework
- **DuckDuckGo Search** - Web search capability
- **Pydantic** - Data validation and modeling
- Additional dependencies as specified in `pyproject.toml`

For a complete list, see the `pyproject.toml` file.

## 🔧 Configuration

### Environment Setup

ARK_CORE uses environment variables for configuration. Follow these steps:

1. **Copy the example environment file:**
   ```bash
   cp .env.example .env
   ```

2. **Edit `.env` with your settings:**
   ```bash
   model_name = models/gemini-2.5-flash
   model_provider = google_genai
   GEMINI_API_KEY = your_api_key_here
   ```

### Changing AI Providers

ARK_CORE supports multiple AI providers. Configure them by editing your `.env` file:

#### Google Gemini (Default)
```bash
model_name = models/gemini-2.5-flash
model_provider = google_genai
GEMINI_API_KEY = your_gemini_api_key
```

#### OpenAI
```bash
model_name = gpt-4
model_provider = openai
OPENAI_API_KEY = your_openai_api_key
```

#### Anthropic Claude
```bash
model_name = claude-3-5-sonnet-20241022
model_provider = anthropic
ANTHROPIC_API_KEY = your_anthropic_api_key
```

#### Other Providers
For other providers, use the LangChain expected environment variable format:
- `PROVIDER_NAME_API_KEY` (e.g., `COHERE_API_KEY`, `HUGGINGFACE_API_KEY`)

**Important**: Make sure to use the exact variable names that LangChain expects for each provider.

### Module Configuration

Additional configuration options can be adjusted in the respective modules:

- **Agent behavior**: `prompts.py`
- **Available tools**: `tools.py`
- **Response formats**: `models.py`
- **CLI settings**: `cli.py`
- **Web UI settings**: `app.py`

### Chainlit Configuration

Create a `.chainlit` file for advanced web UI customization:

```toml
[UI]
name = "ARK Agent"
default_collapse_content = true

[features]
spontaneous_file_upload.enabled = true
multi_modal.enabled = true
```

## 💡 Prompt Engineering Best Practices

To get the best results from ARK_CORE, follow these guidelines when interacting with the agent:

### ✅ Be Clear and Specific

**Good:**
```
Search for the latest news on quantum computing breakthroughs 
in 2026, then create a summary document in the workspace folder.
```

**Bad:**
```
quantum stuff
```

### ✅ Provide Step-by-Step Instructions

**Good:**
```
I need you to:
1. Search for Python best practices for error handling
2. Create a new file called error_handling.md
3. Write a comprehensive guide with code examples
4. Save it in the docs folder
```

**Bad:**
```
make docs about errors
```

### ✅ Include Context and Constraints

**Good:**
```
Find the top 5 machine learning frameworks by GitHub stars. 
Only include frameworks that support Python 3.10+. Format the results 
as a markdown table with columns: Name, Stars, Description.
```

**Bad:**
```
ml frameworks
```

### ✅ Describe Desired Output Format

**Good:**
```
Search for information about the Mars Rover mission. 
Provide a detailed explanation with:
- Mission objectives
- Key findings
- Timeline of major events
- Current status

Format as a structured report.
```

**Bad:**
```
tell me about mars rover
```

### ✅ Break Complex Tasks into Steps

**Good:**
```
First, search for the current exchange rate between USD and EUR. 
Then, calculate the equivalent of $1000 in EUR. Finally, save the 
calculation in a file called exchange_rate.txt with today's date.
```

**Bad:**
```
convert money
```

### Tips for Effective Prompts

1. **Be Explicit**: State exactly what you want the agent to do
2. **Provide Examples**: Show the format or style you expect
3. **Set Boundaries**: Specify any constraints or limitations
4. **Use Action Verbs**: Start with clear actions (search, create, analyze, summarize)
5. **Request Confirmation**: For critical operations, ask the agent to confirm before proceeding
6. **Iterate**: Refine your prompts based on the responses you get

### Example Workflows

#### Research and Documentation
```
Research the latest developments in renewable energy from 
2026. Focus on solar and wind technologies. Create a comprehensive 
report with:
- Executive summary
- Key innovations
- Market trends
- Future outlook
Save as renewable_energy_2024.md in the reports folder.
```

#### Data Processing
```
Search for the population data of the top 10 largest cities 
in the world. Create a CSV file with columns: City, Country, 
Population, Year. Sort by population in descending order. Save as 
cities_data.csv.
```

#### Code Generation
```
Create a Python script that:
1. Reads a CSV file
2. Performs basic data validation
3. Generates a summary statistics report
4. Handles errors gracefully with try-except blocks
Include comments explaining each function. Save as data_processor.py.
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/ark_core
cd ark

# Install in development mode
uv pip install -e .

# Run tests (if available)
pytest

# Run both interfaces for testing
# Terminal 1:
uv run cli.py

# Terminal 2:
uv run chainlit run app.py --port 8000
```

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Salehin**

- GitHub: [@Salehin-07](https://github.com/Salehin-07)
- Portfolio: [mdsalehin.netlify.app](https://mdsalehin.netlify.app)

## 🙏 Acknowledgments

- Built with [LangChain](https://github.com/langchain-ai/langchain) & [LangGraph](https://github.com/langchain-ai/langgraph)
- Web UI powered by [Chainlit](https://github.com/Chainlit/chainlit)
- Uses [DuckDuckGo Search](https://duckduckgo.com/)
- Package management with [uv](https://github.com/astral-sh/uv)

## 📊 Project Status

**Status**: ✅ READY_TO_BUILD

The project is in active development. Features and API may change.

## 🗺️ Roadmap

- [ ] Add authentication to web interface
- [ ] Multi-user support with user-specific workspaces
- [ ] Additional tool integrations (email, calendar, etc.)
- [ ] Docker containerization
- [ ] REST API endpoint
- [ ] Enhanced file preview in web UI
- [ ] Voice input support

---

<div align="center">

**⭐ Star this repo if you find it useful!**

Made with ❤️ by [Salehin](https://github.com/Salehin-07)

</div>
