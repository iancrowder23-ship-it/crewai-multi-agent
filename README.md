# crewai-multi-agent

A multi-agent AI system built with CrewAI and various LLM backends (Ollama, OpenAI, NVIDIA NIM) for collaborative full-stack development tasks. Agents specialize in different roles and work together to generate, review, and deploy code.

## What it does

- Orchestrates multiple specialized AI agents (architect, developer, reviewer, deployer)
- Supports local models via Ollama and cloud models via OpenAI/NVIDIA API
- Generates full-stack web application code from a spec sheet
- Used to build the MilSim SRB management system

## Stack

- Python 3.10+
- [CrewAI](https://github.com/joaomdmoura/crewai)
- Ollama (local LLMs)
- OpenAI / NVIDIA NIM API

## Setup

```bash
pip install crewai ollama openai
python script_XX.py
```

## Notes

These scripts were developed iteratively across multiple sessions — some are standalone experiments, others are components of a larger pipeline. The numbered scripts reflect their development order.
