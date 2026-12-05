# 🤖 Моя нейросеть (Moya Neyroset)

**Мульти-модельный AI-агент**, который объединяет несколько **бесплатных** LLM в одного умного агента.

### Поддерживаемые бесплатные провайдеры

| Провайдер       | Модели                          | Как получить ключ |
|-----------------|----------------------------------|---------------------|
| **Groq**        | Llama 3.3 70B, Mixtral, Gemma2   | [console.groq.com](https://console.groq.com) |
| **OpenRouter**  | Много бесплатных моделей              | [openrouter.ai](https://openrouter.ai) |
| **HuggingFace** | Тысячи моделей                     | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) |
| **Google Gemini** | Gemini 1.5 Flash / 2.0 Flash   | [aistudio.google.com](https://aistudio.google.com) |

Можно использовать **один** ключ или **несколько** одновременно — агент сам выберет доступную модель.

---

## Быстрый старт

### 1. Клонируй репозиторий
```bash
git clone https://github.com/fima4335/moya-neyroset.git
cd moya-neyroset
```

### 2. Установи зависимости
```bash
pip install -r requirements.txt
```

### 3. Настрой API-ключи
Скопируй файл примера и добавь свои ключи:
```bash
cp .env.example .env
```

Открой `.env` и вставь хотя бы **один** ключ:
```env
GROQ_API_KEY=gsk_...
OPENROUTER_API_KEY=sk-or-...
HF_TOKEN=hf_...
GEMINI_API_KEY=AIza...
```

### 4. Запуск
```bash
# Простой чат в терминале
python main.py

# Или веб-интерфейс (Gradio)
python web_ui.py
```

---

## Возможности агента

- Автоматический выбор лучшей доступной модели
- Режим "ансамбль" — опрос нескольких моделей и синтез ответа
- Поддержка системного промпта и памяти диалога
- Лёгкая замена моделей
- Веб-интерфейс на Gradio

---

## Структура проекта

```
moya-neyroset/
├── main.py              # CLI-агент
├── web_ui.py            # Веб-интерфейс
├── agent/
│   ├── __init__.py
│   ├── core.py          # Логика агента
│   ├── providers.py     # Провайдеры LLM
│   └── config.py        # Настройки
├── .env.example
├── requirements.txt
└── README.md
```

---

## Пример использования в коде

```python
from agent import MultiAgent

agent = MultiAgent()

# Обычный запрос
print(agent.chat("Привет! Кто ты?"))

# Ансамбль из нескольких моделей
print(agent.ensemble("Объясни квантовую запутанность простыми словами"))
```

---

Сделано с ❤️ для сообщества.  
Если нравится — поставь ⭐ на репозиторий!
