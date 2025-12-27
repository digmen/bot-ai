import openai
from utils.helpers import check_subscription
from utils.keyboard import get_subscription_keyboard
from config.config import CHANNEL_USERNAME, OPENAI_KEY, TELEGRAM_BOT_TOKEN
import telebot
# Устанавливаем ключ для OpenAI API
openai.api_key = OPENAI_KEY
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

def register_chatgpt_handler(bot: telebot.TeleBot):
    @bot.callback_query_handler(func=lambda call: call.data == "chat_chatgpt")
    
    def chatgpt_command(call):
        chat_id = call.message.chat.id

        # Проверяем подписку на канал
        if not check_subscription(bot, chat_id):
            keyboard = get_subscription_keyboard(CHANNEL_USERNAME)
            bot.send_message(chat_id, "❌ Чтобы пользоваться ботом, пожалуйста, подпишитесь на канал.", reply_markup=keyboard)
            return

        # Приветствуем пользователя
        bot.send_message(chat_id, "🤖 Вас приветствует ChatGPT! Задайте мне любой вопрос.")

        # Устанавливаем обработчик для сообщений
        bot.register_next_step_handler_by_chat_id(chat_id, handle_chatgpt_interaction)

def handle_chatgpt_interaction(message):
    chat_id = message.chat.id
    user_input = message.text

    bot.send_message(chat_id, "🔄 Обрабатываю ваш запрос...")

    try:
        # Отправляем запрос в OpenAI ChatGPT
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=user_input,
            max_tokens=150
        )

        # Получаем ответ от ChatGPT
        chatgpt_response = response.choices[0].text.strip()
        bot.send_message(chat_id, f"💬 Ответ ChatGPT: {chatgpt_response}")

        # Продолжаем взаимодействие с ChatGPT
        bot.send_message(chat_id, "❓ Задайте следующий вопрос или выполните другую команду.")
        bot.register_next_step_handler_by_chat_id(chat_id, handle_chatgpt_interaction)

    except Exception as e:
        bot.send_message(chat_id, f"❌ Ошибка: {e}")
        print(f"Ошибка: {e}")  # Логируем ошибку
