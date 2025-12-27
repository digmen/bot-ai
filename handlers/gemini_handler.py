from telebot import TeleBot

def register_gemini_handler(bot: TeleBot):
    @bot.callback_query_handler(func=lambda call: call.data == "chat_gemini")
    def handle_gemini_chat(call):
        chat_id = call.message.chat.id
        bot.send_message(chat_id, "Вы выбрали чат с Gemini. Введите ваш вопрос:")

        @bot.message_handler(func=lambda message: True)
        def process_gemini_chat(message):
            # Здесь добавьте код для взаимодействия с API Gemini
            response = "Ответ от Gemini"  # Замените на реальный вызов API
            bot.send_message(chat_id, response)
