# Vercel Serverless Function 入口：把 backend/app 的 FastAPI app 暴露給 Vercel
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app.main import app  # noqa: E402,F401
