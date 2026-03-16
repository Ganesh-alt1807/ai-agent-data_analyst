# config.py
# Central configuration for the AI Data Analyst Agent
# All modules import settings from here — never hardcode values elsewhere

import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# ── API Configuration ──────────────────────────────────────────────────────────
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
CLAUDE_MODEL      = "claude-sonnet-4-20250514"
MAX_TOKENS        = 2048

# ── App Settings ───────────────────────────────────────────────────────────────
APP_NAME    = os.getenv("APP_NAME", "AI Data Analyst Agent")
DEBUG       = os.getenv("DEBUG", "False").lower() == "true"
APP_VERSION = "1.0.0"

# ── File Paths ─────────────────────────────────────────────────────────────────
BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
DATA_DIR    = os.path.join(BASE_DIR, "data")
UPLOADS_DIR = os.path.join(DATA_DIR, "uploads")
EXPORTS_DIR = os.path.join(DATA_DIR, "exports")
MEMORY_DB   = os.path.join(DATA_DIR, "memory.db")

# ── Tool Names used by the Agent Router ───────────────────────────────────────
TOOL_SQL_TRAINER       = "sql_trainer"
TOOL_DATASET_ANALYZER  = "dataset_analyzer"
TOOL_CHART_GENERATOR   = "chart_generator"
TOOL_PROJECT_GENERATOR = "project_generator"
TOOL_RESUME_REVIEWER   = "resume_reviewer"
TOOL_INTERVIEW_TRAINER = "interview_trainer"
TOOL_LEARNING_TRACKER  = "learning_tracker"