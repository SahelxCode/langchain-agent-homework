\# Nova - Personal Research Assistant Agent



Nova is an AI-powered research assistant built with LangChain and LangGraph. It uses the ReAct pattern to reason and act using custom tools to help with everyday research tasks.



\## Tools Implemented



\- \*\*calculate\*\* - Evaluates math expressions safely using numexpr

\- \*\*get\_current\_time\*\* - Returns the current date and time for any timezone

\- \*\*search\_wikipedia\*\* - Searches Wikipedia and returns a summary of any topic

\- \*\*get\_weather\*\* - Fetches current weather for any city using wttr.in

\- \*\*save\_note\*\* - Saves research notes to a local notes.txt file

\- \*\*word\_count\*\* - Counts words, characters, and sentences in a given text



\## How to Run



1\. Clone the repo: `git clone https://github.com/SahelxCode/langchain-agent-homework.git`

2\. Create a virtual environment: `python -m venv venv`

3\. Activate it: `venv\\Scripts\\activate`

4\. Install dependencies: `pip install -r requirements.txt`

5\. Create a `.env` file and add your API key: `OPENAI\_API\_KEY=your-key-here`

6\. Run: `python agent.py`



\## Example Conversation

```

You: What time is it in Tokyo?

Nova: It's Tuesday, March 24 2026 - 11:30 PM (Asia/Tokyo)



You: What is 15% of 847?

Nova: 15% of 847 is 127.05



You: Search Wikipedia for the Roman Empire

Nova: The Roman Empire was the post-Republican period of ancient Rome...



You: Save a note that the Roman Empire fell in 476 AD

Nova: Note saved successfully!

```



\## Reflection



The most interesting thing I learned was how the ReAct pattern works, the agent reasons about which tool to use before acting, which makes it feel much smarter than a simple chatbot. The hardest part was setting up the API keys and dealing with billing issues on new accounts. If I had more time, I would add a news search tool and a tool that can summarize any webpage URL.

```



