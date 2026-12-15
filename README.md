# AI Financial Advisor Agent

An LLM agent that answers personal-finance questions, pulls live market data, and explains market moves with recent news. It is built with LangChain, Google Gemini and Streamlit.

## Features
- **Agent with tools:** a LangChain ReAct agent decides when to call:
  - **StockPrice:** live quote, day range, market cap, P/E ratio with an interpretation, dividend and 52-week range (yfinance)
  - **MarketIndex:** Nifty 50, Sensex, S&P 500, NASDAQ, Dow Jones
  - **FinancialNews:** recent articles from the New York Times Article Search API
- **Memory**
  - Short-term: conversation buffer
  - Long-term: user preferences stored in a FAISS vector store with free MiniLM embeddings
- **Ethics guardrail:** refuses requests about fraud, tax evasion, insider trading and other illegal activity
- **Expense analysis:** upload an Excel file with `Category` and `Amount` columns to see your total spending and a chart by category

## Files
| File | Purpose |
|---|---|
| `app1.py` | Streamlit interface |
| `main.py` | Agent setup, tools and the `financial_advisor()` function, plus a command-line demo |
| `tools.py` | Stock, index and news tools |
| `memory.py` | FAISS long-term memory |
| `ethics.py` | Safety check |

## Setup
```sh
pip install -r requirements.txt
```
Set your API keys as environment variables (see `.env.example`):
```sh
# Windows (PowerShell)
$env:GOOGLE_API_KEY="..."
$env:NYT_API_KEY="..."
# macOS / Linux
export GOOGLE_API_KEY="..."
export NYT_API_KEY="..."
```

## Run
```sh
streamlit run app1.py      # web app
python main.py             # command-line chat
```

> This is for education only, not financial advice.
