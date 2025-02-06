# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an experimental directory for browser automation testing using the browser-use library with OpenAI integration. The codebase contains Python scripts for testing browser automation capabilities.

## Key Commands

### Running Tests
```bash
# Test browser-use with OpenAI integration
python test_browser_use.py

# Test simplified browser imports and functionality
python test_simple_browser.py

# Check LLM module availability
python check_llm.py
```

### Environment Setup
The project uses OpenAI API key for LLM integration:
```powershell
$env:OPENAI_API_KEY="your-api-key-here"
```

### Browser-use CLI
```powershell
python -m browser_use.cli --debug
```

## Architecture

### Core Components
- **test_browser_use.py**: Main testing script that creates a browser-use Agent with OpenAI ChatGPT-4o-mini integration for simple web automation tasks
- **test_simple_browser.py**: Diagnostic script for testing imports and library availability
- **check_llm.py**: Utility for inspecting available LLM modules in the browser-use package

### Dependencies
- browser_use library for web automation
- OpenAI Python client for LLM integration
- Standard Python asyncio for handling asynchronous operations

### Key Patterns
- All browser automation uses async/await patterns
- Error handling wraps browser operations to catch setup and dependency issues
- API key configuration is handled through environment variables
- Agent-based approach where tasks are defined as strings and executed autonomously