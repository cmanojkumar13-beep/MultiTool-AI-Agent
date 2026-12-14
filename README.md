# MultiTool AI Agent

An AI agent built with Python, LangChain and Groq. It can decide which tool to use for each question and remembers the conversation.

## Features

- **Calculator**: solves math problems
- **Date and Time**: tells the current date and time
- **Text Analysis**: counts words and characters
- **Memory**: remembers earlier messages in the chat
- **Two ways to use it**: terminal or web interface (Streamlit)

## Tech Stack

- Python
- LangChain
- Groq API (model: `openai/gpt-oss-120b`)
- Streamlit

## Project Structure

```
MultiTool-AI-Agent/
├── agent.py            # Creates the agent and handles memory
├── main.py             # Terminal chat
├── app.py              # Web interface (Streamlit)
├── tools.py            # Calculator, date/time, text analysis tools
├── requirements.txt    # Required libraries
├── .env                # Your API key (not uploaded to GitHub)
└── README.md
```

## Setup

**1. Clone the repository**

```
git clone https://github.com/YOUR-USERNAME/MultiTool-AI-Agent.git
cd MultiTool-AI-Agent
```

**2. Create and activate a virtual environment**

Windows:
```
python -m venv venv
venv\Scripts\activate
```

Mac/Linux:
```
python3 -m venv venv
source venv/bin/activate
```

**3. Install the libraries**

```
pip install -r requirements.txt
```

**4. Add your API key**

Get a free key from https://console.groq.com, then create a file named `.env` in the project folder:

```
GROQ_API_KEY=your_api_key_here
```

## Run

**Terminal version**

```
python main.py
```

**Web version**

```
streamlit run app.py
```

Then open http://localhost:8501 in your browser.

## Example Questions

- `What is 25 * 48?`
- `What is today's date and time?`
- `Count the words in: I am building an AI agent`
- `My name is Ravi` then `What is my name?`

Type `exit` to quit the terminal version.

## Troubleshooting

- **Model not found error**: Groq retires models from time to time. Change the model name in `agent.py` to a current one from https://console.groq.com/docs/models
- **API key error**: make sure the `.env` file exists and contains `GROQ_API_KEY`
- **ModuleNotFoundError**: run `pip install -r requirements.txt` again

## Future Improvements

- Web search tool
- Weather tool
- PDF reader tool
- Online deployment

## Author

Your Name
GitHub: https://github.com/cmanojkumar13-beep/MultiTool-AI-Agent