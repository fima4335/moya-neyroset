#!/usr/bin/env python3
"""
Моя нейросеть — CLI-агент (работает в РФ без VPN)
Запуск: python main.py
"""

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from agent import MultiAgent
from agent.providers import get_available_providers

console = Console()


def main():
    console.print(Panel.fit(
        "[bold cyan]🤖  Моя нейросеть[/bold cyan]\n"
        "[dim]Мульти-модельный AI-агент · работает в РФ без VPN[/dim]",
        border_style="cyan"
    ))

    available = get_available_providers()
    rf = get_available_providers(only_rf=True)

    if not available:
        console.print("[bold red]Ошибка:[/] Не найдено ни одного API-ключа!")
        console.print("Создай файл [cyan].env[/] на основе [cyan].env.example[/]")
        console.print("Рекомендуется: [green]DeepSeek[/] → https://platform.deepseek.com")
        return

    agent = MultiAgent()
    console.print(f"[green]✓[/] Загружено")
    console.print(f"[dim]Доступные: {', '.join(available)}[/]")
    if rf:
        console.print(f"[green]Без VPN:[/] {', '.join(rf)}")
    console.print(f"[dim]Текущий: {agent.provider.name} / {agent.provider.default_model}[/]\n")
    console.print("[dim]Команды: /reset  /info  /ensemble <вопрос>  /provider <имя>  /exit[/]\n")

    while True:
        try:
            user_input = console.input("[bold green]Ты:[/] ").strip()
        except (KeyboardInterrupt, EOFError):
            console.print("\n[dim]Пока![/]")
            break

        if not user_input:
            continue

        if user_input.lower() in ("/exit", "/quit", "выход"):
            console.print("[dim]До свидания![/]")
            break

        if user_input.lower() == "/reset":
            agent.reset()
            console.print("[yellow]История очищена.[/]")
            continue

        if user_input.lower() == "/info":
            console.print(Panel(agent.info(), title="Инфо", border_style="blue"))
            continue

        if user_input.lower().startswith("/provider "):
            name = user_input.split(maxsplit=1)[1].strip()
            try:
                agent.switch_provider(name)
                console.print(f"[green]Переключился на {name}[/]")
            except Exception as e:
                console.print(f"[red]Ошибка:[/] {e}")
            continue

        try:
            if user_input.lower().startswith("/ensemble "):
                question = user_input[10:].strip()
                console.print("[dim]Думаю ансамблем...[/]")
                answer = agent.ensemble(question)
            else:
                console.print("[dim]Думаю...[/]")
                answer = agent.chat(user_input)

            console.print()
            console.print(Panel(Markdown(answer), title="🤖 Агент", border_style="magenta"))
            console.print()

        except Exception as e:
            console.print(f"[bold red]Ошибка:[/] {e}")


if __name__ == "__main__":
    main()
