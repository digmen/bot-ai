from telebot import TeleBot

def register_deepseek_handler(bot: TeleBot):
    @bot.callback_query_handler(func=lambda call: call.data == "chat_deepseek")
    def handle_deepseek_chat(call):
        chat_id = call.message.chat.id

        bot.send_message(chat_id, "Вы выбрали чат с DeepSeek. Введите ваш вопрос:")


        @bot.message_handler(func=lambda message: True)
        def process_deepseek_chat(message):
            # Здесь добавьте код для взаимодействия с API DeepSeek
            response = "Ответ от DeepSeek"  # Замените на реальный вызов API
            bot.send_message(chat_id, response)