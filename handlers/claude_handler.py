from telebot import TeleBot

def register_claude_handler(bot: TeleBot):
    @bot.callback_query_handler(func=lambda call: call.data == "chat_claude")
    def handle_claude_chat(call):
        chat_id = call.message.chat.id

        for _ in range(30):
            bot.send_message(chat_id, "Вы выбрали чат с Claude. Введите ваш вопрос:")

        @bot.message_handler(func=lambda message: True)
        def process_claude_chat(message):
            # Здесь добавьте код для взаимодействия с API Claude
            response = "Ответ от Claude"  # Замените на реальный вызов API
            bot.send_message(chat_id, response)