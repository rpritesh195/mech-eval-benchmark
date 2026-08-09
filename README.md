# mech-eval-benchmark

A simple harness to evaluate Language Models on Mechanical Engineering reasoning questions.

## Features
- Provides a fixed set of synthetic mechanical engineering reasoning questions.
- Supports querying multiple LLMs (OpenAI-compatible via environment variables).
- Includes a stubbed fallback mode that works without API keys.
- Evaluates model answers against gold keywords using a simple scoring rubric.
- Outputs results to a CSV file and prints a summary table to the console.

## Setup

1. **Install requirements:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment:**
   Copy `.env.example` to `.env` and fill in your API keys (optional if you want to use the stubbed fallback).
   ```bash
   cp .env.example .env
   ```

## Usage

Run the evaluation benchmark. By default, it will evaluate `gpt-3.5-turbo` and `gpt-4` using the stubbed mode (if no valid key is set).

```bash
python main.py
```

**Override models:**
```bash
python main.py --models claude-3-opus meta-llama-3-70b
```

## Structure
- `questions.json`: Contains the questions and gold answers.
- `model_client.py`: Handles interactions with LLMs (or the stubbed fallback).
- `evaluator.py`: Implements the simple keyword-based scoring mechanism.
- `main.py`: Coordinates the evaluation pipeline.

## License
MIT License. Copyright (c) 2026 Ritesh Patel.
