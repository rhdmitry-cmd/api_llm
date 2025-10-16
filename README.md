# AI Chat Bots

Два чат-бота для работы с различными AI моделями через сервис-посредник proxyapi.ru:

- **OpenAI Chat Bot** - чат-бот с моделями GPT (GPT-4o, GPT-4o-mini, GPT-3.5-turbo)
- **Claude Chat Bot** - чат-бот с моделями Claude (claude-sonnet-4-5, claude-haiku-3-5, claude-opus-3-5) с поддержкой reasoning на русском языке

Оба бота поддерживают диалоговый режим с сохранением контекста.

## Установка и настройка

1. **Активируйте виртуальное окружение:**
   ```bash
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

2. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Настройте API ключ:**
   - Скопируйте `.example.env` в `.env`: `copy .example.env .env`
   - Откройте файл `.env` и замените `your_api_key_here` на ваш реальный API ключ от proxyapi.ru

## Запуск

### OpenAI чат-бот:
```bash
python openai_chat_bot.py
```

### Claude чат-бот (с reasoning):
```bash
python claude_chat_bot.py
```

### Тестирование:
```bash
# Простой тест OpenAI
python openai_chat_bot.py

# Простой тест Claude
python claude_chat_bot.py
```

## Возможности

- ✅ Диалоговый режим с сохранением контекста
- ✅ Работа через сервис-посредник proxyapi.ru
- ✅ Системные сообщения для настройки поведения AI
- ✅ Команды управления:
  - `quit` - выход из программы
  - `clear` - очистка истории диалога
  - `history` - просмотр истории диалога

## Структура проекта

```
api_3/
├── venv/                 # Виртуальное окружение
├── .env                  # Переменные окружения (API ключ и URL)
├── .example.env          # Пример конфигурации (без секретов)
├── requirements.txt      # Зависимости Python
├── openai_chat_bot.py   # Чат-бот с OpenAI GPT
├── claude_chat_bot.py   # Чат-бот с Anthropic Claude
├── README.md            # Основная документация
├── QUICKSTART.md        # Быстрый старт
└── CLAUDE_GUIDE.md      # Руководство по Claude
```

## Использование в коде

### OpenAI чат-бот:
```python
from openai_chat_bot import ChatBot

# Создание экземпляра бота
bot = ChatBot()

# Установка системного сообщения
bot.set_system_message("Ты полезный помощник")

# Получение ответа
response = bot.get_response("Привет!")
print(response)

# Очистка истории
bot.clear_history()
```

### Claude чат-бот:
```python
from claude_chat_bot import ClaudeChatBot

# Создание экземпляра бота
bot = ClaudeChatBot()

# Установка системного сообщения
bot.set_system_message("Ты полезный AI-ассистент Claude")

# Получение ответа
response = bot.get_response("Привет!")
print(response)

# Переключение модели
bot.set_model("claude-haiku-3-5")

# Настройка максимальных токенов
bot.set_max_tokens(2000)
```

## Настройка сервиса-посредника

В файле `.env` можно настроить:

```env
OPENAI_API_KEY=ваш_api_ключ
OPENAI_BASE_URL=https://api.proxyapi.ru/openai/v1
ANTHROPIC_BASE_URL=https://api.proxyapi.ru/anthropic
```

По умолчанию используется proxyapi.ru, но можно указать любой другой совместимый сервис-посредник.

## Первоначальная настройка

1. **Получите API ключ:**
   - Зарегистрируйтесь на [proxyapi.ru](https://proxyapi.ru)
   - Получите API ключ в личном кабинете

2. **Настройте конфигурацию:**
   ```bash
   # Windows
   copy .example.env .env
   
   # Linux/Mac
   cp .example.env .env
   ```

3. **Отредактируйте .env файл:**
   - Замените `your_api_key_here` на ваш реальный API ключ
   - Остальные настройки обычно не требуют изменения

## Доступные модели

### OpenAI:
- `gpt-4o` (по умолчанию)
- `gpt-4o-mini`
- `gpt-3.5-turbo`

### Claude:
- `claude-sonnet-4-5` (по умолчанию)
- `claude-haiku-3-5`
- `claude-opus-3-5`
