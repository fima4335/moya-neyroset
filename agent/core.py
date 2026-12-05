from typing import List, Dict, Optional
from .providers import create_provider, get_available_providers, LLMProvider
from .config import SYSTEM_PROMPT, DEFAULT_PROVIDER


class MultiAgent:
    """
    Мульти-модельный AI-агент.
    Умеет работать с несколькими бесплатными LLM одновременно.
    """

    def __init__(self, provider: str = "auto", system_prompt: str = SYSTEM_PROMPT):
        self.provider_name = provider
        self.system_prompt = system_prompt
        self.history: List[Dict[str, str]] = []
        self._provider: Optional[LLMProvider] = None

    @property
    def provider(self) -> LLMProvider:
        if self._provider is None:
            self._provider = create_provider(self.provider_name)
        return self._provider

    def _build_messages(self, user_message: str) -> List[Dict[str, str]]:
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.history)
        messages.append({"role": "user", "content": user_message})
        return messages

    def chat(self, message: str, model: Optional[str] = None) -> str:
        """Обычный чат с одной моделью"""
        messages = self._build_messages(message)
        response = self.provider.chat(messages, model=model)

        # Сохраняем историю
        self.history.append({"role": "user", "content": message})
        self.history.append({"role": "assistant", "content": response})

        # Ограничиваем историю (последние 20 сообщений)
        if len(self.history) > 20:
            self.history = self.history[-20:]

        return response

    def ensemble(self, message: str, providers: Optional[List[str]] = None) -> str:
        """
        Запрашивает несколько моделей и делает синтез ответов.
        Очень полезно для сложных вопросов.
        """
        available = get_available_providers()
        if providers:
            targets = [p for p in providers if p in available]
        else:
            targets = available[:3]  # максимум 3 модели

        if not targets:
            return self.chat(message)

        answers = []
        for name in targets:
            try:
                prov = create_provider(name)
                msgs = self._build_messages(message)
                ans = prov.chat(msgs)
                answers.append(f"**{name.upper()}**:\n{ans}")
            except Exception as e:
                answers.append(f"**{name.upper()}**: ошибка — {e}")

        # Синтез
        synthesis_prompt = (
            "Ниже приведены ответы разных моделей на вопрос пользователя.\n"
            "Сделай лучший синтезированный ответ, взяв самое точное и полезное из каждого.\n\n"
            f"Вопрос: {message}\n\n"
            + "\n\n".join(answers)
        )

        final = self.provider.chat(
            [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": synthesis_prompt},
            ]
        )

        self.history.append({"role": "user", "content": message})
        self.history.append({"role": "assistant", "content": final})

        return final

    def reset(self):
        """Очистить историю диалога"""
        self.history = []

    def switch_provider(self, name: str):
        """Переключиться на другого провайдера"""
        self.provider_name = name
        self._provider = None  # пересоздастся при следующем вызове

    def info(self) -> str:
        available = get_available_providers()
        current = self.provider.name
        return (
            f"Текущий провайдер: {current}\n"
            f"Доступные: {', '.join(available) if available else 'нет'}\n"
            f"Модель: {self.provider.default_model}"
        )
