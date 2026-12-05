#!/usr/bin/env python3
"""
Веб-интерфейс для "Моя нейросеть"
Запуск: python web_ui.py
"""

import gradio as gr
from agent import MultiAgent
from agent.providers import get_available_providers

agent = MultiAgent()


def respond(message, history, use_ensemble):
    if not message.strip():
        return history

    try:
        if use_ensemble:
            answer = agent.ensemble(message)
        else:
            answer = agent.chat(message)
    except Exception as e:
        answer = f"Ошибка: {e}"

    history = history + [(message, answer)]
    return history


def reset_chat():
    agent.reset()
    return []


def get_info():
    return agent.info()


with gr.Blocks(title="Моя нейросеть", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 🤖 Моя нейросеть
        **Мульти-модельный AI-агент** на бесплатных LLM (Groq + OpenRouter + HuggingFace + Gemini)
        """
    )

    with gr.Row():
        info_box = gr.Textbox(label="Статус", value=get_info(), interactive=False, scale=3)
        refresh_btn = gr.Button("🔄 Обновить", scale=1)

    chatbot = gr.Chatbot(height=500, label="Диалог", show_copy_button=True)

    with gr.Row():
        msg = gr.Textbox(
            placeholder="Напиши сообщение...",
            show_label=False,
            scale=5,
            container=False,
        )
        ensemble_check = gr.Checkbox(label="Ансамбль", value=False, scale=1)
        send_btn = gr.Button("Отправить", variant="primary", scale=1)

    with gr.Row():
        clear_btn = gr.Button("🗑️ Очистить чат")

    # Events
    send_btn.click(respond, [msg, chatbot, ensemble_check], [chatbot]).then(
        lambda: "", None, [msg]
    )
    msg.submit(respond, [msg, chatbot, ensemble_check], [chatbot]).then(
        lambda: "", None, [msg]
    )
    clear_btn.click(reset_chat, None, [chatbot])
    refresh_btn.click(get_info, None, [info_box])

    gr.Markdown(
        """
        ---
        ### Как получить бесплатные ключи:
        1. **Groq** — [console.groq.com](https://console.groq.com) (самый быстрый)
        2. **OpenRouter** — [openrouter.ai](https://openrouter.ai)
        3. **Google Gemini** — [aistudio.google.com](https://aistudio.google.com)
        4. **HuggingFace** — [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
        """
    )

if __name__ == "__main__":
    available = get_available_providers()
    if not available:
        print("⚠️  Не найдено API-ключей! Создай .env из .env.example")
    else:
        print(f"✓ Доступные провайдеры: {', '.join(available)}")

    demo.launch(share=False)
