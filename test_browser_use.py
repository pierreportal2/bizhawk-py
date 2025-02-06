import asyncio
import os
from browser_use import Agent
from browser_use.llm import ChatOpenAI

async def test_browser_use():
    """Simple test to verify browser-use installation and basic functionality"""
    try:
        # Set environment variable for OpenAI (set OPENAI_API_KEY env var before running)
        if not os.environ.get('OPENAI_API_KEY'):
            raise ValueError("Please set OPENAI_API_KEY environment variable")
        
        # Create OpenAI LLM instance
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
        
        # Create an agent with a simple task
        agent = Agent(
            task="Go to google.com and get the page title",
            llm=llm
        )
        
        print("Starting browser automation test...")
        print("This will open a browser window...")
        
        # Run the agent
        result = await agent.run()
        
        print("Test completed successfully!")
        print(f"Result: {result}")
        
    except Exception as e:
        print(f"Error during test: {e}")
        print("This might be due to missing dependencies or browser setup issues.")

if __name__ == "__main__":
    asyncio.run(test_browser_use())