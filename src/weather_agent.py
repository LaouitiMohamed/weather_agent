"""Weather Agent using LangChain and Groq."""

from langchain_groq import ChatGroq
from src.config import GROQ_API_KEY, GROQ_MODEL
from src.tools import get_weather_tunisia, get_weather_overview_tunisia
import re


class WeatherAgent:
    """A weather agent that can answer questions about Tunisia's weather."""
    
    def __init__(self):
        """Initialize the weather agent."""
        # Initialize the Groq LLM
        self.llm = ChatGroq(
            api_key=GROQ_API_KEY,
            model=GROQ_MODEL,
            temperature=0.5,
            max_tokens=2048
        )
        
        # System prompt with clear instructions
        self.system_prompt = """You are a helpful weather assistant for Tunisia.
        
You have these weather tools available:
1. get_weather_tunisia("city_name") - Get current weather for a city in Tunisia
   Available cities: Tunis, Sfax, Sousse, Gabes, Djerba
2. get_weather_overview() - Get weather overview for Tunisia

IMPORTANT: Always try to fetch actual weather data when asked about weather.

When you need to use a tool, immediately request it and wait for the results.
Then provide a helpful response based on the weather data.

Be conversational and friendly in your responses."""
    
    def ask(self, question: str) -> str:
        """
        Ask the weather agent a question.
        
        Args:
            question: The question about weather in Tunisia
        
        Returns:
            The agent's response with actual weather data
        """
        try:
            # Determine which tool to use based on the question
            if any(city in question.lower() for city in ['sfax', 'sousse', 'gabes', 'djerba']):
                city = next(c.title() for c in ['sfax', 'sousse', 'gabes', 'djerba'] 
                           if c in question.lower())
                weather_data = get_weather_tunisia(city)
            else:
                # Default to Tunis or get overview
                if 'hot' in question.lower() or 'overview' in question.lower() or 'tunisia' in question.lower():
                    weather_data = get_weather_overview_tunisia()
                else:
                    weather_data = get_weather_tunisia("Tunis")
            
            # Now get the LLM to provide a conversational response based on the data
            prompt = f"""{self.system_prompt}

User asked: {question}

Here is the current weather data:
{weather_data}

Based on the weather data above, provide a helpful and conversational response to the user's question."""
            
            response = self.llm.invoke(prompt)
            return response.content
            
        except Exception as e:
            return f"I apologize, but I encountered an error: {str(e)}\n\nPlease check your internet connection and try again."
