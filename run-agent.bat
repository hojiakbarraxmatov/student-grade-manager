@echo off
rem Runs the RAG coding agent (aider + qwen2.5-coder:3b + nomic-embed-text)
call C:\Users\Lenovo\anaconda3\Scripts\activate.bat aider-ai
set OLLAMA_API_BASE=http://127.0.0.1:11434
cd /d "%~dp0"
python agent.py
pause
