# Импортируем библиотеки
from g4f.client import Client
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import nest_asyncio

# Разрешаем вложенные циклы событий
nest_asyncio.apply()

# Ваш API ключ от Telegram Bot
TELEGRAM_API_KEY = 'YOU_API_TG'

# Инициализация клиента для g4f
client = Client()

# Словарь для хранения истории диалогов пользователей
user_dialogs = {}

# Функция для обработки команды /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    user_dialogs[user_id] = []  # Инициализируем пустую историю для нового пользователя
    await update.message.reply_text("Привет! Я твой ИИ-помощник. Напиши мне что-нибудь, и я постараюсь помочь!")

# Функция для обработки текстовых сообщений
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    user_input = update.message.text

    # Отправляем сообщение "Обрабатываю ваш запрос..."
    processing_message = await update.message.reply_text("Обрабатываю ваш запрос...")

    # Добавляем пользовательский ввод в историю диалога
    if user_id not in user_dialogs:
        user_dialogs[user_id] = []  # Создаём историю, если её ещё нет
    user_dialogs[user_id].append({"role": "user", "content": user_input})

    # Отправляем запрос к модели ИИ с историей диалога
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=user_dialogs[user_id],
        web_search=False
    )

    # Получаем ответ модели
    ai_response = response.choices[0].message.content

    # Добавляем ответ модели в историю диалога
    user_dialogs[user_id].append({"role": "assistant", "content": ai_response})

    # Редактируем сообщение "Обрабатываю ваш запрос..." на окончательный ответ
    await context.bot.edit_message_text(
        chat_id=processing_message.chat_id,
        message_id=processing_message.message_id,
        text=ai_response
    )

# Функция для обработки ошибок
async def error(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f"Update {update} caused error {context.error}")

# Основная функция для запуска бота
def main():
    print("Запуск бота...")
    app = Application.builder().token(TELEGRAM_API_KEY).build()

    # Регистрация обработчиков команд
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    # Регистрация обработчика ошибок
    app.add_error_handler(error)

    # Запуск бота
    print("Бот запущен. Ожидание сообщений...")
    app.run_polling(poll_interval=3)

if __name__ == "__main__":
    main()