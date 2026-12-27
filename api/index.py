"""Vercel Python Serverless entrypoint exposing the FastAPI application."""

from __future__ import annotations

import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.main import app, initialize_application  # noqa: E402

initialize_application()
