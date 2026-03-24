import os
import requests
import wikipedia
import numexpr as ne
from datetime import datetime
from zoneinfo import ZoneInfo
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent

load_dotenv()

# ─── TOOLS ───────────────────────────────────────────────

@tool
def calculate(expression: str) -> str:
    """Evaluate a math expression. Examples: '2 + 2', '10 * 5', 'sqrt(16)'"""
    try:
        result = ne.evaluate(expression)
        return str(result)
    except Exception as e:
        return f"Error: {e}"

@tool
def get_current_time(timezone: str = "America/Toronto") -> str:
    """Get the current date and time for a given timezone. Example timezones: 'America/Toronto', 'America/New_York', 'Europe/London', 'Asia/Tokyo'"""
    try:
        tz = ZoneInfo(timezone)
        now = datetime.now(tz)
        return now.strftime(f"%A, %B %d %Y - %I:%M %p ({timezone})")
    except Exception as e:
        return f"Error: {e}"

@tool
def search_wikipedia(query: str) -> str:
    """Search Wikipedia and return a summary of the topic."""
    try:
        summary = wikipedia.summary(query, sentences=4, auto_suggest=True)
        return summary
    except wikipedia.DisambiguationError as e:
        return f"Too vague, try one of these: {e.options[:5]}"
    except Exception as e:
        return f"Error: {e}"

@tool
def get_weather(city: str) -> str:
    """Get the current weather for any city. Example: 'Toronto', 'London', 'Tokyo'"""
    try:
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url, timeout=5)
        return response.text
    except Exception as e:
        return f"Error fetching weather: {e}"

@tool
def save_note(note: str) -> str:
    """Save a note or research finding to a local file called notes.txt"""
    try:
        with open("notes.txt", "a") as f:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
            f.write(f"[{timestamp}] {note}\n")
        return "Note saved successfully!"
    except Exception as e:
        return f"Error saving note: {e}"

@tool
def word_count(text: str) -> str:
    """Count the number of words, characters, and sentences in a given text."""
    words = len(text.split())
    chars = len(text)
    sentences = text.count('.') + text.count('!') + text.count('?')
    return f"Words: {words}, Characters: {chars}, Sentences: {sentences}"

# ─── AGENT SETUP ─────────────────────────────────────────

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    api_key=os.getenv("OPENAI_API_KEY")
)

tools = [calculate, get_current_time, search_wikipedia, get_weather, save_note, word_count]

system_prompt = """You are Nova, a helpful personal research assistant. 
You help users with research, calculations, weather, time, and taking notes.
Always be friendly, concise, and use your tools whenever they would help.
When saving notes, confirm what you saved. When searching Wikipedia, summarize clearly."""

agent = create_react_agent(llm, tools, prompt=system_prompt)

# ─── CONVERSATION LOOP ───────────────────────────────────

print("\n🤖 Nova is ready! Type 'quit' to exit.\n")

conversation_history = []

while True:
    user_input = input("You: ").strip()
    if not user_input:
        continue
    if user_input.lower() in ["quit", "exit", "bye"]:
        print("Nova: Goodbye! 👋")
        break

    conversation_history.append({"role": "user", "content": user_input})

    try:
        result = agent.invoke({"messages": conversation_history})
        response = result["messages"][-1].content
        conversation_history.append({"role": "assistant", "content": response})
        print(f"\nNova: {response}\n")
    except Exception as e:
        print(f"\nNova: Sorry, something went wrong — {e}\n")