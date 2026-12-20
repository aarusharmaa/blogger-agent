# blogger-agent
# Blogger Agent

An AI-powered autonomous blog writing system that uses Large Language Models (LLMs) and agentic workflows to plan, structure, and generate blog content.

## Overview

Blogger Agent automates the blog creation process by breaking it into structured stages. Instead of generating an entire article in one step, the system uses an agent-based workflow to organize ideas, create an outline, and generate the final blog content.

## Features

- **Automated Blog Planning:** Generates structured blog outlines based on the given topic.
- **AI-Powered Content Generation:** Produces blog drafts using LLMs.
- **Agent-Based Workflow:** Separates planning and writing into dedicated stages.
- **Structured Output:** Organizes generated content into a readable blog format.
- **Python-Based Implementation:** Uses a modular Python project structure.

## Tech Stack

- **Language:** Python
- **AI/LLM:** Google Gemini / Google ADK (confirm the exact model and SDK used)
- **Concepts:** Agentic AI, LLMs, Prompt Engineering, Multi-Agent Workflows
- **Environment:** Python Virtual Environment

## Project Structure

```text
bloggeragent/
│
├── agent.py
├── __init__.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/aarusharmaa/blogger-agent.git
cd blogger-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and add the required API credentials.

**Never commit your `.env` file or expose API keys publicly.**

### 5. Run the application

Refer to the entry point and execution instructions in `agent.py`.

## Key Concepts Demonstrated

- Large Language Model integration
- Agent-based task decomposition
- Prompt engineering
- Automated content generation
- Modular Python development

## Author

**Aarushi Sharma**

Computer Science Undergraduate | AI/ML & Software Development

[GitHub](https://github.com/aarusharmaa)
