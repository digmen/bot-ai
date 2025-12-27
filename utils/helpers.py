from config.config import CHANNEL_USERNAME

def check_subscription(bot, chat_id):
    """Проверяет подписку пользователя на канал"""
    try:
        member = bot.get_chat_member(CHANNEL_USERNAME, chat_id)
        return member.status in ["member", "administrator", "creator"]
    except Exception as e:
        print(f"Subscription check error: {e}")
        return False
