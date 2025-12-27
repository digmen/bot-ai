from .weather_handler import register_weather_handlers
from .translate_handler import register_translate_handlers
from .tts_handler import register_tts_handlers
from .stt_handler import register_stt_handlers
from .ai_chats_handler import register_ai_chats_handlers
from .chatgpt_handler import register_chatgpt_handler
from .gemini_handler import register_gemini_handler
from .deepseek_handler import register_deepseek_handler
from .claude_handler import register_claude_handler

def register_all_handlers(bot):
    register_weather_handlers(bot)
    register_translate_handlers(bot)
    register_tts_handlers(bot)
    register_stt_handlers(bot)
    register_ai_chats_handlers(bot)
    register_chatgpt_handler(bot)
    register_gemini_handler(bot)
    register_deepseek_handler(bot)
    register_claude_handler(bot)

