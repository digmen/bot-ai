import telebot
from utils.helpers import check_subscription
from utils.keyboard import get_subscription_keyboard, get_ai_chats_keyboard
from config.config import CHANNEL_USERNAME
from handlers.chatgpt_handler import register_chatgpt_handler
from handlers.gemini_handler import register_gemini_handler
from handlers.deepseek_handler import register_deepseek_handler
from handlers.claude_handler import register_claude_handler

def register_ai_chats_handlers(bot: telebot.TeleBot):
    @bot.callback_query_handler(func=lambda call: call.data == "ai_chats")
    def ai_chats_command(call):
        chat_id = call.message.chat.id
        # Проверяем подписку на канал
        if not check_subscription(bot, chat_id):
            keyboard = get_subscription_keyboard(CHANNEL_USERNAME)
            bot.send_message(chat_id, "❌ Чтобы пользоваться ботом, пожалуйста, подпишитесь на канал.", reply_markup=keyboard)
            return

        # Используем новую клавиатуру для выбора чатов с ИИ
        keyboard = get_ai_chats_keyboard()
        bot.send_message(chat_id, "Выберите чат с ИИ:", reply_markup=keyboard)

    @bot.callback_query_handler(func=lambda call: call.data.startswith("chat_"))
    def handle_ai_chat(call):
        chat_id = call.message.chat.id
        chat_type = call.data.split("_")[1]

        if chat_type == "chatgpt":
            print("chatgpt")
            register_chatgpt_handler(bot)
        elif chat_type == "gemini":
            register_gemini_handler(bot)
        elif chat_type == "deepseek":
            register_deepseek_handler(bot)
        elif chat_type == "claude":
            register_claude_handler(bot)
        elif call.data == "main_menu":
            # Обработка возврата в главное меню
            keyboard = get_main_keyboard()  # Предполагается, что эта функция существует
            bot.send_message(chat_id, "Вы вернулись в главное меню.", reply_markup=keyboard)

