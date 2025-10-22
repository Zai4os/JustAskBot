# Telegram Bot с Google Gemini AI

Telegram бот, который использует последнюю версию Google Gemini AI для ответов на ваши вопросы.

## 🌟 Возможности

- ✅ Интеграция с последней версией Gemini AI (gemini-2.0-flash-exp)
- ✅ Поддержка контекста разговора
- ✅ Простой и понятный интерфейс
- ✅ Готов к развертыванию на сервере
- ✅ Логирование всех операций
- ✅ Обработка длинных ответов (автоматическое разбиение)

## 📋 Требования

- Python 3.8 или выше
- Telegram Bot Token (получить у [@BotFather](https://t.me/BotFather))
- Google AI Studio API Key (получить на [AI Studio](https://aistudio.google.com/app/apikey))

## 🚀 Быстрый старт

### 1. Клонирование и установка зависимостей

```bash
cd /home/tux/Documents/JustAskBot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Настройка переменных окружения

Создайте файл `.env` на основе `.env.example`:

```bash
cp .env.example .env
```

Отредактируйте `.env` и добавьте свои токены:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
GEMINI_API_KEY=your_gemini_api_key_here
```

#### Как получить токены:

**Telegram Bot Token:**
1. Откройте Telegram и найдите [@BotFather](https://t.me/BotFather)
2. Отправьте команду `/newbot`
3. Следуйте инструкциям (придумайте имя и username для бота)
4. Скопируйте полученный токен

**Gemini API Key:**
1. Перейдите на [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Войдите в свой Google аккаунт
3. Нажмите "Create API Key"
4. Скопируйте созданный ключ

### 3. Запуск бота

```bash
python3 bot.py
```

Бот запустится и будет ожидать сообщения в Telegram.

## 🖥️ Развертывание на сервере

### Вариант 1: Запуск в фоновом режиме с помощью screen

```bash
# Установка screen (если не установлен)
sudo apt-get install screen

# Создание новой сессии
screen -S telegram_bot

# Активация виртуального окружения и запуск бота
cd /home/tux/Documents/JustAskBot
source venv/bin/activate
python3 bot.py

# Отключение от сессии (бот продолжит работать)
# Нажмите Ctrl+A, затем D

# Подключение к сессии обратно
screen -r telegram_bot
```

### Вариант 2: Systemd service (рекомендуется)

Создайте файл `/etc/systemd/system/telegram-bot.service`:

```ini
[Unit]
Description=Telegram Gemini Bot
After=network.target

[Service]
Type=simple
User=tux
WorkingDirectory=/home/tux/Documents/JustAskBot
Environment="PATH=/home/tux/Documents/JustAskBot/venv/bin"
ExecStart=/home/tux/Documents/JustAskBot/venv/bin/python3 /home/tux/Documents/JustAskBot/bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Запуск сервиса:

```bash
sudo systemctl daemon-reload
sudo systemctl enable telegram-bot
sudo systemctl start telegram-bot

# Проверка статуса
sudo systemctl status telegram-bot

# Просмотр логов
sudo journalctl -u telegram-bot -f
```

### Вариант 3: Docker (опционально)

Создайте `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY bot.py .
COPY .env .

CMD ["python", "bot.py"]
```

Запуск:

```bash
docker build -t telegram-gemini-bot .
docker run -d --name telegram-bot --restart unless-stopped telegram-gemini-bot
```

## 📱 Использование бота

После запуска найдите своего бота в Telegram и начните диалог:

- `/start` - Начать работу с ботом
- `/help` - Показать справку
- `/clear` - Очистить историю разговора

Просто отправьте любое текстовое сообщение, и бот ответит используя Gemini AI!

## 🔧 Настройка

В файле `bot.py` вы можете изменить:

- **Модель Gemini**: Измените `gemini-2.0-flash-exp` на другую модель (например, `gemini-pro`)
- **Уровень логирования**: Измените `level=logging.INFO` на `level=logging.DEBUG` для более подробных логов

## 📝 Логи

Бот автоматически логирует все операции. Логи включают:
- Полученные сообщения от пользователей
- Ответы от Gemini AI
- Ошибки и исключения

## ⚠️ Важные замечания

- Храните `.env` файл в безопасности, не публикуйте его в открытых репозиториях
- Google AI Studio имеет лимиты на бесплатное использование API
- Бот сохраняет контекст разговора в памяти (очищается при перезапуске)

## 🐛 Решение проблем

**Бот не отвечает:**
- Проверьте правильность токенов в `.env`
- Убедитесь, что бот запущен (`systemctl status telegram-bot`)
- Проверьте логи на наличие ошибок

**Ошибки API:**
- Проверьте валидность Gemini API ключа
- Убедитесь, что не превышен лимит запросов

**Бот падает:**
- Проверьте логи: `sudo journalctl -u telegram-bot -f`
- Убедитесь, что все зависимости установлены

## 📄 Лицензия

Свободное использование для личных и коммерческих целей.

## 🤝 Поддержка

При возникновении проблем проверьте:
1. Логи бота
2. Правильность настройки переменных окружения
3. Доступность API сервисов (Telegram, Google AI)
