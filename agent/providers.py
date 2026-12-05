from openai import OpenAI
from typing import Optional, List, Dict
from .config import PROVIDERS


class LLMProvider:
    """Обёртка над OpenAI-compatible API"""

    def __init__(self, name: str):
        if name not in PROVIDERS:
            raise ValueError(f"Неизвестный провайдер: {name}. Доступные: {list(PROVIDERS.keys())}")

        self.name = name
        self.config = PROVIDERS[name]
        self.api_key = self.config["api_key"]
        self.base_url = self.config["base_url"]
        self.models = self.config["models"]
        self.default_model = self.config["default_model"]
        self.works_in_rf = self.config.get("works_in_rf", False)

        if not self.api_key:
            raise ValueError(f"API-ключ для {name} не найден в .env")

        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
        )

    def chat(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 2048,
    ) -> str:
        model = model or self.default_model

        response = self.client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content or ""

    def is_available(self) -> bool:
        return bool(self.api_key)


def get_available_providers(only_rf: bool = False) -> List[str]:
    """Возвращает список провайдеров, у которых есть ключи"""
    available = []
    for name, cfg in PROVIDERS.items():
        if cfg["api_key"]:
            if only_rf and not cfg.get("works_in_rf", False):
                continue
            available.append(name)
    return available


def create_provider(name: str = "auto") -> LLMProvider:
    """Создаёт провайдер. Если name='auto' — берёт лучший доступный (сначала RF)"""
    if name == "auto":
        # Сначала ищем работающие в РФ
        available_rf = get_available_providers(only_rf=True)
        if available_rf:
            # Приоритет: deepseek > huggingface
            priority = ["deepseek", "huggingface"]
            for p in priority:
                if p in available_rf:
                    return LLMProvider(p)
            return LLMProvider(available_rf[0])

        # Если RF-провайдеров нет — берём любой доступный
        available = get_available_providers()
        if not available:
            raise RuntimeError(
                "Не найдено ни одного API-ключа!\n"
                "Добавь хотя бы один ключ в файл .env\n"
                "Рекомендуется DeepSeek: https://platform.deepseek.com\n"
                "См. .env.example"
            )
        return LLMProvider(available[0])

    return LLMProvider(name)
