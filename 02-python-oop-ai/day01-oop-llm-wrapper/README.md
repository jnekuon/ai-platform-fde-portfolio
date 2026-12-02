# Phase 2, Day 1: OOP Python Foundations for AI Engineering

## Objective
Set up an isolated Python virtual environment (`.venv`) on RHEL and implement an object-oriented `LLMModel` class using `__init__`, `self`, type hints, and stateful usage tracking methods.

## Key Concepts & Verification
- Configured `.venv` and `.gitignore` to isolate project dependencies from RHEL system Python.
- Built `LLMModel` class (`llm_model.py`) encapsulating model metadata, token counters, and cost calculation.
- Verified independent instance state across simulated local (`vLLM`) and cloud (`Vertex AI`) model objects.
