import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
HF_TOKEN = os.getenv("HF_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

DEFAULT_PROVIDER = os.getenv("DEFAULT_PROVIDER", "auto")

# Провайдеры (приоритет — работающие в РФ без VPN)
PROVIDERS = {
    "deepseek": {
        "base_url": "https://api.deepseek.com",
        "api_key": DEEPSEEK_API_KEY,
        "models": [
            "deepseek-chat",
            "deepseek-reasoner",
        ],
        "default_model": "deepseek-chat",
        "works_in_rf": True,
    },
    "huggingface": {
        "base_url": "https://router.huggingface.co/v1",
        "api_key": HF_TOKEN,
        "models": [
            "meta-llama/Meta-Llama-3.1-8B-Instruct",
            "Qwen/Qwen2.5-7B-Instruct",
            "mistralai/Mistral-7B-Instruct-v0.3",
            "google/gemma-2-9b-it",
        ],
        "default_model": "meta-llama/Meta-Llama-3.1-8B-Instruct",
        "works_in_rf": True,
    },
    "openrouter": {
        "base_url": "https://openrouter.ai/api/v1",
        "api_key": OPENROUTER_API_KEY,
        "models": [
            "meta-llama/llama-3.3-70b-instruct:free",
            "google/gemma-2-9b-it:free",
            "qwen/qwen-2.5-7b-instruct:free",
        ],
        "default_model": "meta-llama/llama-3.3-70b-instruct:free",
        "works_in_rf": False,
    },
    "groq": {
        "base_url": "https://api.groq.com/openai/v1",
        "api_key": GROQ_API_KEY,
        "models": [
            "llama-3.3-70b-versatile",
            "llama-3.1-8b-instant",
            "mixtral-8x7b-32768",
        ],
        "default_model": "llama-3.3-70b-versatile",
        "works_in_rf": False,
    },
    "gemini": {
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "api_key": GEMINI_API_KEY,
        "models": [
            "gemini-2.0-flash",
            "gemini-1.5-flash",
        ],
        "default_model": "gemini-2.0-flash",
        "works_in_rf": False,
    },
}

SYSTEM_PROMPT = """Ты — умный и дружелюбный AI-ассистент из проекта "Моя нейросеть".
Ты работаешь на бесплатных/доступных моделях и стараешься давать максимально полезные и точные ответы.
Отвечай на языке пользователя.
""".strip()
