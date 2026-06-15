# 🦁 Zoo Guide Agent (Google ADK)

A Multi-Agent AI application built using Google Agent Development Kit (ADK), Gemini API, and Wikipedia integration.

## Project Overview

Zoo Guide Agent is an AI-powered assistant that helps users learn about animals.

The system uses a multi-agent workflow:

* Greeter Agent → welcomes users
* Research Agent → collects animal information
* Wikipedia Tool → fetches external knowledge
* Formatter Agent → generates user-friendly responses

## Features

* Multi-agent architecture
* Google ADK integration
* Gemini model support
* Wikipedia knowledge retrieval
* Interactive web interface
* Local deployment support

## Tech Stack

* Python
* Google ADK
* Gemini API
* LangChain
* Wikipedia API
* VS Code

## Folder Structure

```plaintext
zoo_guide_agent/
├── agent.py
├── __init__.py
├── requirements.txt
├── .gitignore
```

## Installation

```bash
pip install -r requirements.txt
adk web
```

Open:

```plaintext
http://127.0.0.1:8000
```

## Example Questions

* Tell me about lions
* What do elephants eat?
* Where do polar bears live?

## Author

Madhuradarshini RM
Computer Science Engineering
Gen AI Academy APAC Edition
