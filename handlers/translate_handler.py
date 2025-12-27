import requests
import telebot
from utils.helpers import check_subscription
from utils.keyboard import get_subscription_keyboard
from config.config import DEEPL_API_KEY, CHANNEL_USERNAME

def register_translate_handlers(bot: telebot.TeleBot):
    @bot.callback_query_handler(func=lambda call: call.data == "translate")
    def handle_translate_button(call):
        chat_id = call.message.chat.id
        bot.send_message(chat_id, "Введите текст для перевода в формате: /translate [язык] [текст]")

    @bot.message_handler(commands=['translate'])
    def translate_command(message):
        chat_id = message.chat.id

        # Проверяем подписку на канал
        if not check_subscription(bot, chat_id):
            keyboard = get_subscription_keyboard(CHANNEL_USERNAME)
            bot.send_message(chat_id, "❌ Чтобы пользоваться ботом, подпишитесь на канал.", reply_markup=keyboard)
            return

        args = message.text.split(" ", 2)
        if len(args) < 3:
            bot.send_message(chat_id, "❌ Использование: /translate [язык] [текст]")
            return

        lang, text = args[1], args[2]

        headers = {"Authorization": f"DeepL-Auth-Key {DEEPL_API_KEY}"}
        data = {"text": [text], "target_lang": lang.upper()}

        response = requests.post("https://api.deepl.com/v2/translate", headers=headers, data=data)

        if response.status_code == 200:
            translation = response.json()["translations"][0]["text"]
            bot.send_message(chat_id, f"📜 Перевод: {translation}")
        else:
            error_message = response.json().get("message", "Неизвестная ошибка.")
            bot.send_message(chat_id, f"⚠️ Ошибка API: {error_message}")
