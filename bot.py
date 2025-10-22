#!/usr/bin/env python3
"""
Telegram Bot с интеграцией Google Gemini AI
Бот принимает текстовые сообщения и отвечает используя Gemini AI
"""

import os
import logging
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)
import google.generativeai as genai

# Загрузка переменных окружения
load_dotenv()

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Получение токенов из переменных окружения
TELEGRAM_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

# Проверка наличия токенов
if not TELEGRAM_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN не найден в переменных окружения")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY не найден в переменных окружения")

# Настройка Google Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Использование последней версии Gemini
model = genai.GenerativeModel('gemini-2.0-flash-exp')


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /start"""
    user = update.effective_user
    welcome_message = (
        f"Привет, {user.first_name}! 👋\n\n"
        "Я бот с интеграцией Google Gemini AI.\n"
        "Просто отправь мне любой вопрос, и я отвечу используя Gemini AI.\n\n"
        "Доступные команды:\n"
        "/start - Показать это сообщение\n"
        "/help - Помощь\n"
        "/clear - Очистить историю разговора"
    )
    await update.message.reply_text(welcome_message)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /help"""
    help_text = (
        "📖 *Как использовать бота:*\n\n"
        "1. Просто отправьте мне текстовое сообщение\n"
        "2. Я обработаю ваш запрос через Gemini AI\n"
        "3. Получите ответ\n\n"
        "*Команды:*\n"
        "/start - Начать работу с ботом\n"
        "/help - Показать эту справку\n"
        "/clear - Очистить историю разговора\n\n"
        "Бот поддерживает контекст разговора в рамках сессии."
    )
    await update.message.reply_text(help_text, parse_mode='Markdown')


async def clear_history(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Очистка истории разговора"""
    user_id = update.effective_user.id
    if 'chat_sessions' in context.bot_data and user_id in context.bot_data['chat_sessions']:
        del context.bot_data['chat_sessions'][user_id]
    await update.message.reply_text("✅ История разговора очищена!")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик текстовых сообщений"""
    user_id = update.effective_user.id
    user_message = update.message.text
    
    logger.info(f"Получено сообщение от {user_id}: {user_message}")
    
    # Отправка индикатора "печатает..."
    await update.message.chat.send_action(action="typing")
    
    try:
        # Инициализация хранилища сессий чата если его нет
        if 'chat_sessions' not in context.bot_data:
            context.bot_data['chat_sessions'] = {}
        
        # Создание или получение сессии чата для пользователя
        if user_id not in context.bot_data['chat_sessions']:
            context.bot_data['chat_sessions'][user_id] = model.start_chat(history=[])
        
        chat_session = context.bot_data['chat_sessions'][user_id]
        
        # Отправка сообщения в Gemini и получение ответа
        response = chat_session.send_message(user_message)
        ai_response = response.text
        
        logger.info(f"Ответ Gemini для {user_id}: {ai_response[:100]}...")
        
        # Отправка ответа пользователю
        # Telegram имеет лимит 4096 символов на сообщение
        if len(ai_response) > 4096:
            # Разбиваем длинный ответ на части
            for i in range(0, len(ai_response), 4096):
                await update.message.reply_text(ai_response[i:i+4096])
        else:
            await update.message.reply_text(ai_response)
            
    except Exception as e:
        logger.error(f"Ошибка при обработке сообщения: {e}")
        error_message = (
            "❌ Произошла ошибка при обработке вашего запроса.\n"
            "Попробуйте еще раз или используйте /clear для очистки истории."
        )
        await update.message.reply_text(error_message)


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик ошибок"""
    logger.error(f"Ошибка: {context.error}")


def main() -> None:
    """Запуск бота"""
    logger.info("Запуск бота...")
    
    # Создание приложения
    application = Application.builder().token(TELEGRAM_TOKEN).build()
    
    # Регистрация обработчиков команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("clear", clear_history))
    
    # Регистрация обработчика текстовых сообщений
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Регистрация обработчика ошибок
    application.add_error_handler(error_handler)
    
    # Запуск бота
    logger.info("Бот успешно запущен и готов к работе!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
