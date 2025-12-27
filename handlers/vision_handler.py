import requests
from utils.helpers import check_subscription
from utils.keyboard import get_subscription_keyboard, get_main_keyboard
from config.config import HUGGING_FACE_KEY, TELEGRAM_BOT_TOKEN

def register_vision_handlers(bot):
    @bot.callback_query_handler(func=lambda call: call.data == "vision")
    def vision_button_handler(call):
        chat_id = call.message.chat.id
        
        if not check_subscription(bot, chat_id):
            keyboard = get_subscription_keyboard(CHANNEL_USERNAME)
            bot.send_message(
                chat_id, 
                "❌ Чтобы пользоваться ботом, пожалуйста, подпишитесь на канал.", 
                reply_markup=keyboard
            )
            return
        
        bot.send_message(chat_id, "📸 Пожалуйста, отправьте фотографию для анализа")

    @bot.message_handler(content_types=['photo'])
    def vision_command(message):
        # Ваш код обработки фото...
        pass
