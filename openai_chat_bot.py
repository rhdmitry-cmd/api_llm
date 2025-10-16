import os
from openai import OpenAI
from dotenv import load_dotenv
import httpx

# Загружаем переменные окружения из .env файла
load_dotenv()

class ChatBot:
    def __init__(self):
        """Инициализация чат-бота с OpenAI API через сервис-посредник"""
        # Создаем httpx клиент с увеличенным таймаутом
        http_client = httpx.Client(timeout=60.0)
        
        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL", "https://api.proxyapi.ru/openai/v1"),
            http_client=http_client
        )
        self.messages = []
        self.model = "gpt-4o"
    
    def add_message(self, role: str, content: str):
        """Добавляет сообщение в историю диалога"""
        self.messages.append({"role": role, "content": content})
    
    def get_response(self, user_message: str) -> str:
        """Получает ответ от AI и сохраняет контекст диалога"""
        # Добавляем сообщение пользователя
        self.add_message("user", user_message)
        
        try:
            # Отправляем запрос к API
            chat_completion = self.client.chat.completions.create(
                model=self.model,
                messages=self.messages
            )
            
            # Получаем ответ
            ai_response = chat_completion.choices[0].message.content
            
            # Добавляем ответ AI в историю
            self.add_message("assistant", ai_response)
            
            return ai_response
            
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
        self.messages = [{"role": "system", "content": system_message}]


def main():
    """Основная функция для тестирования чат-бота"""
    print("Чат-бот с OpenAI API запущен!")
    print("Введите 'quit' для выхода, 'clear' для очистки истории, 'history' для просмотра истории")
    print("-" * 60)
    
    # Создаем экземпляр чат-бота
    bot = ChatBot()
    
    # Устанавливаем системное сообщение (опционально)
    bot.set_system_message("Ты полезный AI-ассистент. Отвечай на русском языке.")
    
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
                    role_symbol = "Вы" if msg["role"] == "user" else "AI"
                    print(f"{i+1}. {role_symbol}: {msg['content']}")
                continue
            
            # Если ввод пустой, пропускаем
            if not user_input:
                continue
            
            # Получаем ответ от бота
            print("\nAI: ", end="")
            response = bot.get_response(user_input)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\nПрограмма завершена пользователем")
            break
        except Exception as e:
            print(f"\nПроизошла ошибка: {str(e)}")


if __name__ == "__main__":
    main()
