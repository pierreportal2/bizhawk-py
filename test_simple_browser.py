"""
Simplified test to check browser-use with OpenAI
"""
import asyncio
import os
from openai import OpenAI

# Try different import approaches
try:
    from browser_use import Agent
    from anthropic import Anthropic
    print("Using Anthropic as fallback...")
    
    # Create a dummy Anthropic client to test structure
    llm = Anthropic(api_key="sk-test-dummy")  # This won't work but let's see the structure
    
except Exception as e:
    print(f"Cannot create LLM: {e}")
    
# Let's just test if the imports work
print("Testing imports...")
try:
    from browser_use import Agent
    print("✓ Agent import successful")
    
    from browser_use.llm.base import BaseChatModel  
    print("✓ BaseChatModel import successful")
    
    # Check what's available in the package
    import browser_use
    print(f"browser_use version: {getattr(browser_use, '__version__', 'unknown')}")
    
except Exception as e:
    print(f"Import error: {e}")