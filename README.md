# AI Code Evaluator

A benchmarking tool that evaluates LLM coding capabilities by sending coding challenges to AI models, executing their generated solutions, and grading them against automated test suites.

## Features

- **10 Coding Problems** across Arrays, Strings, Recursion, Dynamic Programming, Stacks, Hash Maps, and Search
- **Automated Grading** — executes LLM-generated code against test cases with pass/fail reporting
- **Performance Analytics** — pass rate by difficulty, category, latency analysis, and results distribution
- **Code Review** — view generated code alongside test results for each problem
- **Model Comparison** — benchmark Claude Sonnet vs Claude Haiku

## Architecture

```
Problem Bank → LLM API → Code Extraction → Sandboxed Execution → Test Grading → Analytics Dashboard
```

## Tech Stack

- **Python 3.12** — core language
- **Anthropic Claude API** — LLM code generation
- **Streamlit** — interactive dashboard
- **Plotly** — performance visualizations
- **pandas** — data analysis

## Setup

```bash
git clone https://github.com/YOUR_USERNAME/ai-code-evaluator.git
cd ai-code-evaluator
pip install -r requirements.txt
streamlit run app.py
```

## Usage

1. Enter your Anthropic API key in the sidebar
2. Select which problems and difficulty levels to evaluate
3. Click "Run Evaluation" to benchmark the model
4. Explore results, analytics, and generated code

## Screenshots

![Results](screenshots/results.png)

## License

MIT
