import telebot
import openai
from utils.helpers import check_subscription
from utils.keyboard import get_subscription_keyboard
from config.config import WHISPER_API_KEY, CHANNEL_USERNAME
import os
from openai import OpenAI
from pydub import AudioSegment

# Устанавливаем ключ для OpenAI API
openai.api_key = WHISPER_API_KEY
client = OpenAI(api_key=WHISPER_API_KEY)

def register_stt_handlers(bot: telebot.TeleBot):
    @bot.callback_query_handler(func=lambda call: call.data == "stt")
    def stt_command(call):
        chat_id = call.message.chat.id

        # Проверяем подписку
        if not check_subscription(bot, chat_id):
            keyboard = get_subscription_keyboard(CHANNEL_USERNAME)
            bot.send_message(
                chat_id, 
                "❌ Чтобы пользоваться ботом, подпишитесь на канал.", 
                reply_markup=keyboard
            )
            return

        # Запрашиваем голосовое сообщение
        bot.send_message(chat_id, "🎙 Пожалуйста, отправьте голосовое сообщение для распознавания текста.")

    @bot.message_handler(content_types=['voice'])
    def voice_message_handler(message):
        chat_id = message.chat.id

        bot.send_message(chat_id, "🔄 Обрабатываю голосовое сообщение...")

        try:
            # Получаем файл голосового сообщения
            file_info = bot.get_file(message.voice.file_id)
            file_path = file_info.file_path
            file = bot.download_file(file_path)

            # Записываем в файл
            voice_ogg = "voice.ogg"
            voice_mp3 = "voice.mp3"
            with open(voice_ogg, "wb") as audio_file:
                audio_file.write(file)

            # Конвертируем OGG в MP3
            audio = AudioSegment.from_file(voice_ogg, format="ogg")
            audio.export(voice_mp3, format="mp3")

            # Отправляем файл в OpenAI Whisper
            with open(voice_mp3, "rb") as audio_file:
                response = client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file
                )

            # Проверяем ответ от API
            transcription = response.text.strip() if hasattr(response, "text") else None
            if transcription:
                bot.send_message(chat_id, f"📝 Транскрипция: {transcription}")
            else:
                bot.send_message(chat_id, "❌ Не удалось распознать текст.")

        except Exception as e:
            bot.send_message(chat_id, f"❌ Ошибка: {e}")
            print(f"Ошибка: {e}")  # Логируем ошибку

        finally:
            # Удаляем временные файлы
            if os.path.exists(voice_ogg):
                os.remove(voice_ogg)
            if os.path.exists(voice_mp3):
                os.remove(voice_mp3)
