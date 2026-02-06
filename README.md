# Customer Churn Analysis Agent

## Overview

This project implements an intelligent agent system designed to analyze customer data for churn risk and make automated business decisions. Built with LangChain and powered by Groq's high-performance LLM inference, it orchestrates multiple analysis chains to provide actionable insights.

## Features

- **Multi-Agent Orchestration**: Intelligently routes queries between analysis and decision-making tasks.
- **Customer Analysis**: Evaluates customer churn risk factors (demos/placeholders in `customer_chain`).
- **Financial Analysis**: Assesses financial exposure and implications (demos/placeholders in `finance_chain`).
- **Automated Decision Making**: Uses an agent to synthesize data and recommend actions with confidence scores.
- **High-Performance LLM**: Utilizes `openai/gpt-oss-120b` via Groq for fast and accurate reasoning.

## Project Structure

```
langchain-final-project/
├── data/               # Data storage
├── ingestion/          # Data ingestion scripts
├── langchain_layer/    # Core LangChain logic
│   ├── agent/          # Agents (e.g., decision_agent)
│   ├── chains/         # Specific logic chains (customer, finance)
│   ├── intent/         # Intent classification
│   └── orchestration/  # Main execution flow
├── llm/                # LLM configuration (Groq)
├── run.py              # Main entry point for running queries
└── requirements.txt    # Project dependencies
```

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd LANGCHAIN_FINAL_PROJECT
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```


## Usage

To run the analysis agent, execute the `run.py` script:

```bash
python run.py
```

This will trigger the default query defined in `run.py` (analyzing churn risk for a specific customer) and print the agent's decision/analysis.

## Customization

- **Prompts**: Modify prompts in `langchain_layer/` to adjust the agent's behavior.
- **LLM**: Change the model settings in `llm/groq_llm.py`.
- **Data**: Update data loaders in `ingestion/` to connect to your real data sources.
