# config.py
# Central place for all project settings.

# ---------- File upload settings ----------
ALLOWED_EXTENSIONS = [".csv", ".xlsx"]   # file types we accept
MAX_FILE_SIZE_MB = 50                    # reject files bigger than this
CSV_ENCODINGS = ["utf-8", "utf-8-sig", "latin-1"]  # tried in order
PREVIEW_ROWS = 10                        # rows shown in the preview

# ---------- Outlier detection settings (used later) ----------
IQR_MULTIPLIER = 1.5
ZSCORE_THRESHOLD = 3.0
ISOLATION_FOREST_CONTAMINATION = 0.05

# ---------- AI settings (used later) ----------
AI_PROVIDER = "ollama"                 # "ollama" (local, free) or "openai" (any OpenAI-compatible API)
AI_TIMEOUT_SECONDS = 180               # the first answer is slow while the model loads
AI_TEMPERATURE = 0.2                   # low = more factual, less creative
AI_CONTEXT_TOKENS = 4096               # how much text the model can read at once

OLLAMA_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3.2"              # use "llama3.2:1b" if your PC is slow

# Optional external provider. The API key is read from the environment
# variable OPENAI_API_KEY, never stored in code.
OPENAI_BASE_URL = "https://api.openai.com/v1"
OPENAI_MODEL = "gpt-4o-mini"