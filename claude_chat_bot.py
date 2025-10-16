import os
from anthropic import Anthropic
from dotenv import load_dotenv
import httpx

# Загружаем переменные окружения из .env файла
load_dotenv()

class ClaudeChatBot:
    def __init__(self):
        """Инициализация чат-бота с Anthropic Claude через сервис-посредник"""
        # Создаем httpx клиент с увеличенным таймаутом
        http_client = httpx.Client(timeout=60.0)
        
        self.client = Anthropic(
            api_key=os.getenv("OPENAI_API_KEY"),  # Используем тот же ключ
            base_url=os.getenv("ANTHROPIC_BASE_URL", "https://api.proxyapi.ru/anthropic"),
            http_client=http_client
        )
        self.messages = []
        self.model = "claude-sonnet-4-5"
        self.max_tokens = 2000  # Должно быть больше reasoning_tokens
        self.show_reasoning = True  # Показывать ли рассуждения
        self.reasoning_tokens = 1024  # Токены для reasoning (минимум 1024)
    
    def add_message(self, role: str, content: str):
        """Добавляет сообщение в историю диалога"""
        self.messages.append({"role": role, "content": content})
    
    def get_response(self, user_message: str) -> str:
        """Получает ответ от Claude и сохраняет контекст диалога"""
        # Добавляем сообщение пользователя
        self.add_message("user", user_message)
        
        try:
            # Отправляем запрос к API с включенным reasoning
            request_params = {
                "model": self.model,
                "max_tokens": self.max_tokens,
                "messages": [
                    {
                        "role": msg["role"],
                        "content": [
                            {
                                "type": "text",
                                "text": msg["content"]
                            }
                        ]
                    } for msg in self.messages
                ]
            }
            
            # Добавляем параметр thinking для включения reasoning
            if self.show_reasoning:
                request_params["thinking"] = {
                    "type": "enabled",
                    "budget_tokens": self.reasoning_tokens
                }
            
            message = self.client.messages.create(**request_params)
            
            # Обрабатываем ответ с учетом reasoning
            response_text = ""
            reasoning_text = ""
            
            for content_block in message.content:
                if content_block.type == "text":
                    response_text = content_block.text
                elif content_block.type == "thinking":
                    # Для ThinkingBlock извлекаем thinking атрибут
                    reasoning_text = getattr(content_block, 'thinking', str(content_block))
            
            # Формируем полный ответ с reasoning
            full_response = ""
            if reasoning_text and self.show_reasoning:
                full_response += f"[РАССУЖДЕНИЯ]\n{reasoning_text}\n\n[ОТВЕТ]\n{response_text}"
            else:
                full_response = response_text
            
            # Добавляем ответ Claude в историю (только основной текст)
            self.add_message("assistant", response_text)
            
            return full_response
            
        except httpx.TimeoutException:
            return "Ошибка: Превышено время ожидания ответа от сервера. Попробуйте еще раз."
        except httpx.ConnectError:
            return "Ошибка: Не удается подключиться к серверу. Проверьте интернет-соединение."
        except httpx.HTTPStatusError as e:
            return f"Ошибка HTTP {e.response.status_code}: {e.response.text}"
        except Exception as e:
            return f"Ошибка при обращении к API: {str(e)}"
    
    def clear_history(self):
        """Очищает историю диалога"""
        self.messages = []
    
    def get_history(self):
        """Возвращает текущую историю диалога"""
        return self.messages
    
    def set_system_message(self, system_message: str):
        """Устанавливает системное сообщение для контекста"""
        # Очищаем историю и добавляем системное сообщение
        self.messages = [{"role": "user", "content": f"System: {system_message}"}]
    
    def set_model(self, model: str):
        """Устанавливает модель Claude"""
        self.model = model
    
    def set_max_tokens(self, max_tokens: int):
        """Устанавливает максимальное количество токенов"""
        self.max_tokens = max_tokens
    
    def toggle_reasoning(self):
        """Переключает отображение рассуждений"""
        self.show_reasoning = not self.show_reasoning
        return self.show_reasoning
    
    def set_reasoning_tokens(self, tokens: int):
        """Устанавливает количество токенов для reasoning"""
        self.reasoning_tokens = tokens


def main():
    """Основная функция для тестирования чат-бота Claude"""
    print("Claude Chat Bot с Anthropic API запущен!")
    print("Введите 'quit' для выхода, 'clear' для очистки истории, 'history' для просмотра истории")
    print("Дополнительные команды:")
    print("  'model <название>' - смена модели")
    print("  'tokens <число>' - смена max_tokens")
    print("  'reasoning' - переключение отображения рассуждений")
    print("  'reasoning_tokens <число>' - настройка токенов для reasoning")
    print("-" * 80)
    
    # Создаем экземпляр чат-бота
    bot = ClaudeChatBot()
    
    # Устанавливаем системное сообщение (опционально)
    bot.set_system_message("""Ты полезный AI-ассистент Claude. 

ВАЖНО: Все свои рассуждения и размышления веди ТОЛЬКО на русском языке. 
Когда думаешь над задачей, формулируй свои мысли на русском языке.
Отвечай пользователю также на русском языке.

Пример правильного рассуждения:
"Пользователь спрашивает о математической задаче. Нужно решить пошагово:
1. Сначала вычислю первое действие
2. Затем второе действие  
3. Получу итоговый ответ"

Следуй этому формату для всех рассуждений.""")
    
    while True:
        try:
            # Получаем ввод от пользователя
            user_input = input("\nВы: ").strip()
            
            # Проверяем команды
            if user_input.lower() == 'quit':
                print("До свидания!")
                break
            elif user_input.lower() == 'clear':
                bot.clear_history()
                print("История диалога очищена")
                continue
            elif user_input.lower() == 'history':
                print("\nИстория диалога:")
                for i, msg in enumerate(bot.get_history()):
                    role_symbol = "Вы" if msg["role"] == "user" else "Claude"
                    print(f"{i+1}. {role_symbol}: {msg['content']}")
                continue
            elif user_input.lower().startswith('model '):
                new_model = user_input[6:].strip()
                bot.set_model(new_model)
                print(f"Модель изменена на: {new_model}")
                continue
            elif user_input.lower().startswith('tokens '):
                try:
                    new_tokens = int(user_input[7:].strip())
                    bot.set_max_tokens(new_tokens)
                    print(f"Максимальное количество токенов изменено на: {new_tokens}")
                except ValueError:
                    print("Ошибка: Введите корректное число для токенов")
                continue
            elif user_input.lower() == 'reasoning':
                reasoning_status = bot.toggle_reasoning()
                status_text = "включено" if reasoning_status else "отключено"
                print(f"Отображение рассуждений {status_text}")
                continue
            elif user_input.lower().startswith('reasoning_tokens '):
                try:
                    new_tokens = int(user_input[16:].strip())
                    bot.set_reasoning_tokens(new_tokens)
                    print(f"Токены для reasoning изменены на: {new_tokens}")
                except ValueError:
                    print("Ошибка: Введите корректное число для токенов reasoning")
                continue
            
            # Если ввод пустой, пропускаем
            if not user_input:
                continue
            
            # Получаем ответ от бота
            print("\nClaude: ", end="")
            response = bot.get_response(user_input)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\nПрограмма завершена пользователем")
            break
        except Exception as e:
            print(f"\nПроизошла ошибка: {str(e)}")


if __name__ == "__main__":
    main()
