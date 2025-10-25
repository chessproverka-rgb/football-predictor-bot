import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from utils.features import calculate_team_strength, predict_match
from utils.api_loader_footballorg import get_team_stats

# ВСТАВЬ СВОЙ ТОКЕН
BOT_TOKEN = "7003395456:AAGH9UBtTR3d3_upNhrEh0DpYgZbZwszCu0"

# Настройка логов
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# Загружаем команды при запуске
print("⏳ Загружаем данные из API...")
teams = get_team_stats()
print(f"✅ Загружено {len(teams)} команд")

# Печатаем список всех доступных команд
print("📋 Список доступных команд:")
for team in teams.keys():
    print(" -", team)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "⚽ Привет! Я бот, который прогнозирует исход матчей.\n"
        "Напиши, например: Arsenal;Liverpool"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if ";" not in text:
        await update.message.reply_text("❗ Формат должен быть: Команда1;Команда2")
        return

    try:
        home_team, away_team = [t.strip() for t in text.split(";")]
        home_data = teams[home_team]
        away_data = teams[away_team]

        home_strength = calculate_team_strength(home_data, home=True)
        away_strength = calculate_team_strength(away_data, home=False)
        home_prob, draw_prob, away_prob = predict_match(home_strength, away_strength)

        msg = (
            f"📊 Прогноз:\n\n"
            f"Сила {home_team}: {home_strength:.2f}\n"
            f"Сила {away_team}: {away_strength:.2f}\n\n"
            f"{home_team} победит: {home_prob * 100:.1f}%\n"
            f"Ничья: {draw_prob * 100:.1f}%\n"
            f"{away_team} победит: {away_prob * 100:.1f}%"
        )
        await update.message.reply_text(msg)

    except KeyError:
        await update.message.reply_text("❌ Одна из команд не найдена в базе. Попробуй другую.")

async def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("🤖 Бот запущен. Открой Telegram и напиши ему сообщение.")
    app.run_polling()

if __name__ == "__main__":
    import asyncio
    try:
        asyncio.get_event_loop().run_until_complete(main())
    except RuntimeError:
        # Если event loop уже запущен (например, в некоторых IDE) — просто запускаем напрямую
        import nest_asyncio
        nest_asyncio.apply()
        asyncio.run(main())

