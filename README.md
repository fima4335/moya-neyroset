# 🤖 Моя нейросеть (Moya Neyroset)

**Мульти-модельный AI-агент**, который работает **в России без VPN**.

### Провайдеры (приоритет — работают без VPN в РФ)

| Провайдер          | Модели                        | Без VPN в РФ | Как получить ключ |
|-------------------|-------------------------------|---------------|---------------------|
| **DeepSeek**      | DeepSeek-V3, DeepSeek-R1      | ✅ Да          | [platform.deepseek.com](https://platform.deepseek.com) |
| **Hugging Face**  | Llama, Qwen, Mistral, Gemma   | ✅ Да          | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) |
| OpenRouter        | много моделей                   | ❌ Нет         | нужен VPN |
| Groq              | Llama, Mixtral                | ❌ Нет         | нужен VPN |
| Google Gemini     | Gemini Flash                  | ❌ Нет         | нужен VPN |

**Рекомендация:** начни с **DeepSeek** — он сейчас один из лучших и стабильно работает из России.

---

## Быстрый старт (через Git Bash / терминал)

```bash
# 1. Клонируем
git clone https://github.com/fima4335/moya-neyroset.git
cd moya-neyroset

# 2. Устанавливаем зависимости
pip install -r requirements.txt

# 3. Создаём .env
cp .env.example .env
```

Открой файл `.env` и вставь **хотя бы один** ключ:

```env
DEEPSEEK_API_KEY=sk-...
HF_TOKEN=hf_...
```

### Запуск

```bash
# Терминальный чат
python main.py

# Или веб-интерфейс
python web_ui.py
```

---

## Как получить ключи (без VPN)

### 1. DeepSeek (рекомендуется)
1. Зайди на [platform.deepseek.com](https://platform.deepseek.com)
2. Зарегистрируйся (можно через Google/почту)
3. Перейди в API Keys → Create API Key
4. Скопируй ключ и вставь в `.env`

### 2. Hugging Face
1. [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. Create new token (права Read достаточно)
3. Вставь в `.env` как `HF_TOKEN`

---

## Команды в чате

- `/reset` — очистить историю
- `/info` — показать текущий провайдер
- `/ensemble <вопрос>` — спросить несколько моделей и сделать синтез
- `/provider deepseek` или `/provider huggingface`
- `/exit` — выход

---

Сделано для работы **без VPN из России**.
