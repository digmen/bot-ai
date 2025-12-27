# import telebot
# import requests
# import json
# import telebot
# from io import BytesIO
# import pydub
# from openai import OpenAI
# import openai
# import io
# import requests
# import torch
# from PIL import Image
# from transformers import MllamaForConditionalGeneration, AutoProcessor

# from config.config import (TELEGRAM_BOT_TOKEN, OPENAI_API_KEY, HUBSPOT_API_KEY, 
#                     DEEPL_API_KEY, NEWS_API_KEY, OPENWEATHER_API_KEY, 
#                     NOWPAYMENTS_API_KEY, ELEVENLABS_API_KEY, WHISPER_API_KEY,
#                     GEMINI_KEY, HUGGING_FACE_KEY, DEEPSEEK_KEY, LEMONFOX_API_KEY,
#                     GOOGLE_SEARCH_API_KEY, WIKIMEDIA_API_KEY ,VOICE_ID)

# # Объявляем переменную channel_username глобально
# channel_username = "@testtesttesttestssdd"  # Замените на ваш канал

# # ==========================
# # 🔹 СОЗДАЁМ БОТА
# # ==========================
# bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

# # Словарь для хранения выбранного языка пользователей
# user_languages = {}

# # Функция для проверки подписки на канал
# def check_subscription(chat_id):
#     try:
#         member = bot.get_chat_member(channel_username, chat_id)
#         return member.status in ["member", "administrator", "creator"]
#     except Exception as e:
#         print(e)
#         return False  # Если произошла ошибка, считаем, что пользователь не подписан

# # ==========================
# # 🔹 КОМАНДА /vision (АНАЛИЗ ФОТО)
# # ==========================
# # Загружаем модель и процессор
# # model_id = "meta-llama/Llama-3.2-11B-Vision-Instruct"
# # model = MllamaForConditionalGeneration.from_pretrained(
# #     model_id,
# #     torch_dtype=torch.bfloat16,
# #     device_map="auto",
# #     low_cpu_mem_usage=True
# # )
# # processor = AutoProcessor.from_pretrained(model_id)

# # @bot.callback_query_handler(func=lambda call: call.data == "vision")
# # def vision_button_handler(call):
# #     chat_id = call.message.chat.id
    
# #     # Проверяем подписку на канал
# #     if not check_subscription(chat_id):
# #         keyboard = telebot.types.InlineKeyboardMarkup()
# #         btn_subscribe = telebot.types.InlineKeyboardButton("Подписаться на канал", url=f"https://t.me/{channel_username[1:]}")
# #         keyboard.add(btn_subscribe)
# #         bot.send_message(chat_id, "❌ Чтобы пользоваться ботом, пожалуйста, подпишитесь на канал.", reply_markup=keyboard)
# #         return
    
# #     # Запрашиваем фото у пользователя
# #     bot.send_message(chat_id, "📸 Пожалуйста, отправьте фотографию для анализа")

# # @bot.message_handler(content_types=['photo'])
# # def vision_command(message):
#     bot.send_message(message.chat.id, "📸 Анализирую изображение...")

#     try:
#         # Получаем информацию о файле изображения
#         file_info = bot.get_file(message.photo[-1].file_id)
#         file_url = f"https://api.telegram.org/file/bot{TELEGRAM_BOT_TOKEN}/{file_info.file_path}"

#         # Проверка доступности изображения
#         image_response = requests.get(file_url)
#         if image_response.status_code != 200:
#             bot.send_message(message.chat.id, "⚠️ Не удалось загрузить изображение.")
#             send_main_buttons(message.chat.id)
#             return

#         # Загружаем изображение для анализа
#         image = Image.open(requests.get(file_url, stream=True).raw)

#         # Формируем сообщение для модели
#         messages = [
#             {"role": "user", "content": [
#                 {"type": "image"},
#                 {"type": "text", "text": "Пожалуйста, опиши это изображение"}
#             ]}
#         ]
#         input_text = processor.apply_chat_template(messages, add_generation_prompt=True)
#         inputs = processor(
#             image,
#             input_text,
#             add_special_tokens=False,
#             return_tensors="pt"
#         ).to(model.device)

#         # Генерируем ответ
#         output = model.generate(**inputs, max_new_tokens=30)
#         result = processor.decode(output[0])

#         # Отправляем результат пользователю
#         bot.send_message(message.chat.id, f"🔎 Результат анализа: {result}")

#         # После анализа показываем главное меню снова
#         send_main_buttons(message.chat.id)

#     except Exception as e:
#         # Логируем и обрабатываем ошибки
#         bot.send_message(message.chat.id, f"⚠️ Произошла ошибка при анализе изображения: {str(e)}")
#         send_main_buttons(message.chat.id)

# # ==========================
# # 🐹 КОМАНДА /tts (ТЕКСТ В ГОЛОС)
# # ==========================
# openai.api_key = OPENAI_API_KEY
# @bot.callback_query_handler(func=lambda call: call.data == "tts")
# def tts_command(call):
#     chat_id = call.message.chat.id

#     # Проверяем подписку на канал
#     if not check_subscription(chat_id):
#         keyboard = telebot.types.InlineKeyboardMarkup()
#         btn_subscribe = telebot.types.InlineKeyboardButton("Подписаться на канал", url=f"https://t.me/{channel_username[1:]}")
#         keyboard.add(btn_subscribe)
#         bot.send_message(chat_id, "❌ Чтобы пользоваться ботом, пожалуйста, подпишитесь на канал.", reply_markup=keyboard)
#         return

#     # Запрашиваем текст у пользователя
#     bot.send_message(chat_id, "Введите текст для преобразования в голос:")
#     bot.register_next_step_handler(call.message, process_tts)

# def process_tts(message):
#     chat_id = message.chat.id
#     text = message.text

#     bot.send_message(chat_id, "🔄 Начинаю обработку текста в голос...")
    
#     try:
#         response = openai.audio.speech.create(
#             model="tts-1",
#             voice="alloy",  # Можно заменить на другой голос
#             input=text
#         )

#         file_path = f"tts_{chat_id}.mp3"
#         with open(file_path, "wb") as f:
#             f.write(response.content)

#         with open(file_path, "rb") as audio:
#             bot.send_voice(chat_id, audio)
#     except Exception as e:
#         bot.send_message(chat_id, f"Ошибка при обработке текста: {e}")

# # ==========================
# # 🔹 КОМАНДА /translate (ПЕРЕВОД)
# # ==========================
# @bot.callback_query_handler(func=lambda call: call.data == "translate")
# def handle_translate_button(call):
#     chat_id = call.message.chat.id
#     bot.send_message(chat_id, "Введите текст для перевода в формате: /translate [язык] [текст]")

# @bot.message_handler(commands=['translate'])
# def translate_command(message):
#     chat_id = message.chat.id

#     # Проверяем подписку на канал
#     if not check_subscription(chat_id):
#         keyboard = telebot.types.InlineKeyboardMarkup()
#         btn_subscribe = telebot.types.InlineKeyboardButton("Подписаться на канал", url=f"https://t.me/{channel_username[1:]}")
#         keyboard.add(btn_subscribe)
#         bot.send_message(chat_id, "❌ Чтобы пользоваться ботом, пожалуйста, подпишитесь на канал.", reply_markup=keyboard)
#         return

#     args = message.text.split(" ", 2)
#     if len(args) < 3:
#         bot.send_message(chat_id, "❌ Использование: /translate [язык] [текст]")
#         return

#     lang, text = args[1], args[2]

#     headers = {"Authorization": f"Bearer {DEEPL_API_KEY}"}
#     data = {"text": text, "target_lang": lang.upper()}

#     response = requests.post("https://api-free.deepl.com/v2/translate", headers=headers, json=data)

#     if response.status_code == 200:
#         translation = response.json().get("translations", [{}])[0].get("text", "⚠️ Ошибка перевода.")
#         bot.send_message(chat_id, f"📜 Перевод: {translation}")
#     else:
#         error_message = response.json().get("message", "Неизвестная ошибка.")
#         bot.send_message(chat_id, f"⚠️ Ошибка при обращении к API перевода: {error_message}")

# # ==========================
# # 🔹 КОМАНДА /stt (РАСПОЗНАВАНИЕ ГОЛОСА)
# # ==========================
# # Инициализация клиента OpenAI
# client = OpenAI(api_key=WHISPER_API_KEY)

# @bot.callback_query_handler(func=lambda call: call.data == "stt")
# def stt_command(call):
#     chat_id = call.message.chat.id

#     # Проверяем подписку на канал
#     if not check_subscription(chat_id):
#         keyboard = telebot.types.InlineKeyboardMarkup()
#         btn_subscribe = telebot.types.InlineKeyboardButton("Подписаться на канал", url=f"https://t.me/{channel_username[1:]}")
#         keyboard.add(btn_subscribe)
#         bot.send_message(chat_id, "❌ Чтобы пользоваться ботом, пожалуйста, подпишитесь на канал.", reply_markup=keyboard)
#         return

#     # Запрашиваем голосовое сообщение у пользователя
#     bot.send_message(chat_id, "🎙 Пожалуйста, отправьте голосовое сообщение:")

# @bot.message_handler(content_types=['voice'])
# def voice_message_handler(message):
#     bot.send_message(message.chat.id, "🎙 Распознаю голос...")

#     try:
#         # Получаем информацию о файле
#         file_info = bot.get_file(message.voice.file_id)
#         file_url = f"https://api.telegram.org/file/bot{TELEGRAM_BOT_TOKEN}/{file_info.file_path}"

#         # Загружаем файл
#         file_data = requests.get(file_url).content

#         # Преобразуем байты в файлоподобный объект
#         audio_file = io.BytesIO(file_data)
#         audio_file.name = "voice_message.oga"  # Добавляем имя файла

#         # Используем pydub для преобразования формата
#         try:
#             # Конвертируем в wav
#             audio = pydub.AudioSegment.from_ogg(audio_file)
#             wav_file = io.BytesIO()
#             audio.export(wav_file, format="wav")
#             wav_file.seek(0)
#             wav_file.name = "voice_message.wav"
#         except Exception as e:
#             bot.send_message(message.chat.id, "⚠️ Ошибка при конвертации аудио.")
#             print(f"Conversion error: {str(e)}")
#             return

#         try:
#             # Отправляем файл в OpenAI для транскрипции
#             transcript = client.audio.transcriptions.create(
#                 model="whisper-1",
#                 file=wav_file,
#                 language="ru"  # или можно определять язык автоматически, убрав этот параметр
#             )

#             # Отправляем результат пользователю
#             if transcript.text:
#                 bot.send_message(message.chat.id, f"📜 Распознанный текст: {transcript.text}")
#             else:
#                 bot.send_message(message.chat.id, "⚠️ Не удалось распознать текст.")

#         except Exception as e:
#             bot.send_message(message.chat.id, f"⚠️ Ошибка при распознавании: {str(e)}")
#             print(f"Transcription error: {str(e)}")

#     except Exception as e:
#         bot.send_message(message.chat.id, f"⚠️ Произошла ошибка: {str(e)}")
#         print(f"General error: {str(e)}")

#     chat_id = message.chat.id
#     city = message.text.strip()

#     if not city:
#         bot.send_message(chat_id, "❌ Введите город.")
#         return

#     url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
#     response = requests.get(url).json()

#     if response.get("cod") != 200:
#         bot.send_message(chat_id, "⚠️ Город не найден.")
#         return

#     temp = response["main"]["temp"]
#     description = response["weather"][0]["description"]
#     bot.send_message(chat_id, f"🌤 Погода в {city}: {temp}°C, {description}")

# # ==========================
# # 🔹 КОМАНДА /crm (CRM HUBSPOT)
# # ==========================
# @bot.message_handler(commands=['crm'])
# def crm_command(message):
#     headers = {"Authorization": f"Bearer {HUBSPOT_API_KEY}"}
#     response = requests.get("https://api.hubapi.com/crm/v3/objects/contacts", headers=headers).json()

#     contacts = response.get("results", [])
#     if not contacts:
#         bot.send_message(message.chat.id, "📁 В CRM нет клиентов.")
#         return

#     msg = "\n".join([f"👤 {c['properties']['email']}" for c in contacts])
#     bot.send_message(message.chat.id, f"📜 Клиенты CRM:\n{msg}")

# # ==========================
# # 🔹 ВЫБОР ПОДПИСКИ И ОПЛАТА
# # ==========================
# @bot.message_handler(commands=['subscription'])
# def subscription_command(message):
#     text = """
# <b>💳 Выберите подписку:</b>

# 🔹 <b>Бесплатный</b> – 10 сообщений в день  
# 🔹 <b>Про (9.99€)</b> – 100 сообщений в день + Голосовые  
# 🔹 <b>Альфа (39.99€)</b> – Безлимитный доступ ко всему  

# 💰 <b>Оплатите подписку в USDT, BTC, ETH</b>
# """
#     keyboard = telebot.types.InlineKeyboardMarkup()
#     btn1 = telebot.types.InlineKeyboardButton("💳 Оплатить", callback_data="pay_subscription")
#     keyboard.add(btn1)

#     bot.send_message(message.chat.id, text, parse_mode="HTML", reply_markup=keyboard)

# @bot.callback_query_handler(func=lambda call: call.data == "pay_subscription")
# def process_payment(call):
#     url = "https://api.nowpayments.io/v1/payment"
#     headers = {"x-api-key": NOWPAYMENTS_API_KEY, "Content-Type": "application/json"}
#     data = {
#         "price_amount": 9.99,
#         "price_currency": "eur",
#         "pay_currency": "usdt",
#         "order_id": str(call.message.chat.id),
#         "order_description": "Подписка AIxBiz"
#     }

#     response = requests.post(url, headers=headers, json=data).json()
#     payment_url = response.get("invoice_url", "⚠️ Ошибка платежа.")

#     bot.send_message(call.message.chat.id, f"💰 Оплатите подписку по ссылке: {payment_url}")

import telebot
from config.config import TELEGRAM_BOT_TOKEN
from handlers.vision_handler import register_vision_handlers
from handlers.tts_handler import register_tts_handlers
from handlers.stt_handler import register_stt_handlers
from handlers.weather_handler import register_weather_handlers
from handlers.translate_handler import register_translate_handlers
from utils.keyboard import get_main_keyboard, get_ai_chats_keyboard
from handlers.ai_chats_handler import register_ai_chats_handlers
from handlers.chatgpt_handler import register_chatgpt_handler
from handlers.gemini_handler import register_gemini_handler
from handlers.deepseek_handler import register_deepseek_handler
from handlers.claude_handler import register_claude_handler
# Инициализация бота
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

# Регистрация всех обработчиков
def register_handlers():
    register_vision_handlers(bot)
    register_tts_handlers(bot)
    register_stt_handlers(bot)
    register_weather_handlers(bot)
    register_translate_handlers(bot)
    register_ai_chats_handlers(bot)
    register_chatgpt_handler(bot)
    register_gemini_handler(bot)
    register_deepseek_handler(bot)
    register_claude_handler(bot)

@bot.message_handler(commands=['start'])
def start_command(message):
    chat_id = message.chat.id
    keyboard = get_main_keyboard()
    bot.send_message(
        chat_id,
        "👋 Добро пожаловать! Выберите действие:",
        reply_markup=keyboard
    )

if __name__ == "__main__":
    register_handlers()
    bot.polling()