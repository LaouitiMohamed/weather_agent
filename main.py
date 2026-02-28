"""Main entry point for the Weather Agent demo."""

import sys
from src.weather_agent import WeatherAgent


def main():
    """Run the weather agent demo."""
    print("=" * 60)
    print("🌍 Tunisia Weather Agent - Powered by LangChain & Groq")
    print("=" * 60)
    print()
    
    # Initialize the agent
    print("Initializing Weather Agent...")
    agent = WeatherAgent()
    print("✅ Agent ready!\n")
    
    # Example questions
    example_questions = [
        "What's the weather like in Tunis, Tunisia?",
        "Tell me about the weather in Sfax",
        "Is it hot in Tunisia right now?",
    ]
    
    # Run example queries
    print("Running example queries:\n")
    print("-" * 60)
    
    for i, question in enumerate(example_questions, 1):
        print(f"\n📌 Query {i}: {question}")
        print("-" * 60)
        response = agent.ask(question)
        print(f"\n🤖 Agent Response:\n{response}")
        print("-" * 60)
    
    print("\n" + "=" * 60)
    print("✨ Demo completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting... Goodbye! 👋")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
