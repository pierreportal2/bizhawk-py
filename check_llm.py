import pkgutil
import browser_use.llm

print("Available modules in browser_use.llm:")
for importer, modname, ispkg in pkgutil.iter_modules(browser_use.llm.__path__, browser_use.llm.__name__ + '.'):
    print(f"  {modname}")

# Try to find OpenAI implementation
try:
    from openai import OpenAI
    from browser_use.llm.base import BaseChatModel
    print("\nFound base classes")
    
    # Look for examples or factory functions
    import browser_use
    print("\nTrying to find example usage...")
    
except Exception as e:
    print(f"Error: {e}")