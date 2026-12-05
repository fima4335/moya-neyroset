#!/usr/bin/env python3
"""
Веб-интерфейс "Моя нейросеть"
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
        **Мульти-модельный AI-агент** · работает **в России без VPN**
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
        ### Как получить ключи без VPN:
        1. **DeepSeek** (рекомендуется) — [platform.deepseek.com](https://platform.deepseek.com)
        2. **Hugging Face** — [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
        """
    )

if __name__ == "__main__":
    available = get_available_providers()
    rf = get_available_providers(only_rf=True)
    if not available:
        print("⚠️  Не найдено API-ключей! Создай .env из .env.example")
        print("Рекомендуется DeepSeek: https://platform.deepseek.com")
    else:
        print(f"✓ Доступные: {', '.join(available)}")
        if rf:
            print(f"✓ Без VPN: {', '.join(rf)}")

    demo.launch(share=False)
