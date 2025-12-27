import telebot
import requests
from config.config import ELEVENLABS_API_KEY, CHANNEL_USERNAME ,VOICE_ID
from utils.helpers import check_subscription
from utils.keyboard import get_subscription_keyboard

def register_tts_handlers(bot: telebot.TeleBot):
    @bot.callback_query_handler(func=lambda call: call.data == "tts")
    def tts_command(call):
        chat_id = call.message.chat.id

        # Проверяем подписку на канал
        if not check_subscription(bot, chat_id):
            keyboard = get_subscription_keyboard(CHANNEL_USERNAME)
            bot.send_message(chat_id, "❌ Чтобы пользоваться ботом, пожалуйста, подпишитесь на канал.", reply_markup=keyboard)
            return

        # Запрашиваем текст у пользователя
        bot.send_message(chat_id, "Введите текст для преобразования в голос:")
        bot.register_next_step_handler(call.message, process_tts)

    def process_tts(message):
        chat_id = message.chat.id
        text = message.text

        if not text:
            bot.send_message(chat_id, "❌ Пожалуйста, введите текст для преобразования в голос.")
            return

        bot.send_message(chat_id, "🔄 Начинаю обработку текста в голос...")

        try:
            headers = {
                "xi-api-key": ELEVENLABS_API_KEY,
                "Content-Type": "application/json"
            }
            data = {
                "text": text,
                "voice_settings": {
                    "stability": 0,
                    "similarity_boost": 0
                }
            }

            response = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}", headers=headers, json=data)

            if response.status_code == 200:
                file_path = f"tts_{chat_id}.mp3"
                with open(file_path, "wb") as f:
                    f.write(response.content)

                with open(file_path, "rb") as audio:
                    bot.send_voice(chat_id, audio)
            else:
                bot.send_message(chat_id, f"⚠️ Ошибка при обращении к API преобразования текста в голос: {response.text}")

        except Exception as e:
            bot.send_message(chat_id, f"Ошибка при обработке текста: {e}")