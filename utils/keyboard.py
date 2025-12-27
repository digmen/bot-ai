from telebot import types

    # """Создает основную клавиатуру бота"""
def get_main_keyboard():
    keyboard = types.InlineKeyboardMarkup()
    
    btn_vision = types.InlineKeyboardButton("📸 Анализ фото", callback_data="vision")
    btn_tts = types.InlineKeyboardButton("🎙 Текст в голос", callback_data="tts")
    btn_translate = types.InlineKeyboardButton("🌐 Перевод", callback_data="translate")
    btn_weather = types.InlineKeyboardButton("🌤 Погода", callback_data="weather")
    btn_stt = types.InlineKeyboardButton("🎙 Распознавание голоса", callback_data="stt")
    btn_ai_chat = types.InlineKeyboardButton("🤖 Чат с ИИ", callback_data="ai_chats")

    keyboard.row(btn_vision)
    keyboard.row(btn_tts)
    keyboard.row(btn_stt)
    keyboard.row(btn_weather)
    keyboard.row(btn_translate)
    keyboard.row(btn_ai_chat)

    return keyboard

    # """Создает клавиатуру для подписки на канал"""
def get_subscription_keyboard(channel_username):
    keyboard = types.InlineKeyboardMarkup()
    btn_subscribe = types.InlineKeyboardButton(
        "Подписаться на канал", 
        url=f"https://t.me/{channel_username[1:]}"
    )
    keyboard.add(btn_subscribe)
    return keyboard

def get_ai_chats_keyboard():
    """Создает клавиатуру для выбора чатов с ИИ"""
    keyboard = types.InlineKeyboardMarkup()
    
    # Кнопки для различных чатов с ИИ
    btn_chatgpt = types.InlineKeyboardButton("ChatGPT", callback_data="chat_chatgpt")
    btn_gemini = types.InlineKeyboardButton("Gemini", callback_data="chat_gemini")
    btn_deepseek = types.InlineKeyboardButton("DeepSeek", callback_data="chat_deepseek")
    btn_claude = types.InlineKeyboardButton("Claude", callback_data="chat_claude")
    
    # Добавляем кнопки в клавиатуру
    keyboard.add(btn_chatgpt, btn_gemini)
    keyboard.add(btn_deepseek, btn_claude)
    
    return keyboard

def register_handlers(bot):
    @bot.callback_query_handler(func=lambda call: call.data == "ai_chats")
    def ai_chats_command(call):
        chat_id = call.message.chat.id
        # Здесь можно добавить проверку подписки, если необходимо
        keyboard = get_ai_chats_keyboard()
        bot.send_message(chat_id, "Выберите чат с ИИ:", reply_markup=keyboard)

    @bot.callback_query_handler(func=lambda call: call.data.startswith("chat_"))
    def handle_ai_chat(call):
        chat_id = call.message.chat.id
        chat_type = call.data.split("_")[1]

        if chat_type == "chatgpt":
            bot.send_message(chat_id, "Вы выбрали ChatGPT! Какой вопрос у вас есть?")
            # Здесь добавьте логику для обработки вопросов к ChatGPT
        elif chat_type == "gemini":
            bot.send_message(chat_id, "Вы выбрали Gemini!")
            # Логика для Gemini
        elif chat_type == "deepseek":
            bot.send_message(chat_id, "Вы выбрали DeepSeek!")
            # Логика для DeepSeek
        elif chat_type == "claude":
            bot.send_message(chat_id, "Вы выбрали Claude!")
            # Логика для Claude
        elif call.data == "main_menu":
            keyboard = get_main_keyboard()
            bot.send_message(chat_id, "Вы вернулись в главное меню.", reply_markup=keyboard)
