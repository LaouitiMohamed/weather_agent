# 🌍 Tunisia Weather Agent - LangChain Demo

A beginner-friendly LangChain agent that checks the weather in Tunisia using Groq's free API.

## 📁 Project Structure

```
projet/
├── .env                      # Your Groq API key (already created)
├── requirements.txt          # Python dependencies
├── main.py                   # Entry point - Run this to start the demo
├── src/
│   ├── __init__.py          # Package initialization
│   ├── config.py            # Configuration and environment setup
│   ├── tools.py             # Weather tools/functions for the agent
│   └── weather_agent.py     # Main agent logic using LangChain
└── README.md                # This file
```

## 🚀 Getting Started

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Demo
```bash
python main.py
```

The demo will:
- Initialize the Weather Agent
- Ask 3 example questions about Tunisia's weather
- Display responses from the LLM

## 🛠️ How It Works

### Key Components:

1. **Config (`src/config.py`)**: Loads your Groq API key from `.env` and sets the model (`mixtral-8x7b-32768`)

2. **Tools (`src/tools.py`)**: Defines two tools the agent can use:
   - `get_weather_tunisia(city)`: Get weather for a specific city
   - `get_weather_overview_tunisia()`: Quick weather overview

3. **Agent (`src/weather_agent.py`)**: 
   - Creates a ChatGroq LLM instance
   - Uses `create_tool_calling_agent` from LangChain
   - Sets up prompts and executor
   - Processes user questions and uses tools automatically

4. **Main (`main.py`)**: Entry point demonstrating the agent with example questions

## 📊 Groq Model Used

**`mixtral-8x7b-32768`** - A free, powerful open-source model by Mistral AI
- Fast inference
- Good for conversational tasks
- Perfect for agent-based applications

## 🌡️ Weather Data

Uses the free **Open-Meteo API** (no API key needed):
- Real-time weather data
- Coverage: Tunis, Sfax, Sousse, Gabes, Djerba
- Data includes: Temperature, humidity, wind speed, conditions

## 🎯 Next Steps

### Customize the Agent:
1. Add more cities in `src/tools.py`
2. Modify the system prompt in `src/weather_agent.py`
3. Add more tools (e.g., forecasts, alerts)

### Make it Interactive:
Replace the demo with this in `main.py`:
```python
while True:
    user_input = input("\n🤔 Ask about weather in Tunisia: ")
    if user_input.lower() in ['quit', 'exit']:
        break
    response = agent.ask(user_input)
    print(f"\n🤖 {response}")
```

## 💡 Learning Points

- **LangChain**: Framework for building LLM applications
- **Tool Calling Agents**: How LLMs can use external tools
- **Groq Integration**: Using groq-langchain for fast inference
- **Prompting**: System prompts guide agent behavior
- **Error Handling**: Graceful error management in agents

## 📚 Useful Resources

- [LangChain Docs](https://python.langchain.com)
- [Groq Console](https://console.groq.com)
- [Open-Meteo API](https://open-meteo.com)

---

Happy learning! 🚀
