#!/usr/bin/env bash

# Activate venv if exists
if [ -d ".venv" ]; then
    source .venv/bin/activate
fi

# Run FastAPI (port bisa diubah via argumen)
PORT=${1:-9000}

uvicorn app.main:app --reload --host 127.0.0.1 --port $PORT
