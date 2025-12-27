from utils.helpers import check_subscription
from utils.keyboard import get_subscription_keyboard
from config.config import OPENWEATHER_API_KEY, CHANNEL_USERNAME
import requests

def register_weather_handlers(bot):
    @bot.callback_query_handler(func=lambda call: call.data == "weather")
    def weather_command(call):
        chat_id = call.message.chat.id

        # Проверяем подписку на канал
        if not check_subscription(bot, chat_id):
            keyboard = get_subscription_keyboard(CHANNEL_USERNAME)
            bot.send_message(chat_id, "❌ Чтобы пользоваться ботом, пожалуйста, подпишитесь на канал.", reply_markup=keyboard)
            return

        # Запрашиваем у пользователя название города
        bot.send_message(chat_id, "Введите название города для получения прогноза погоды:")
        bot.register_next_step_handler(call.message, process_weather)

    def process_weather(message):
        chat_id = message.chat.id
        city_name = message.text

        bot.send_message(chat_id, "🔄 Получаю данные о погоде...")

        try:
            weather_data = get_weather(city_name)
            bot.send_message(chat_id, weather_data)
        except Exception as e:
            bot.send_message(chat_id, f"Ошибка при получении данных о погоде: {e}")

def get_weather(city_name):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={OPENWEATHER_API_KEY}&units=metric&lang=ru"
    response = requests.get(url)
    data = response.json()

    if data["cod"] != 200:
        raise Exception(data["message"])

    city = data["name"]
    country = data["sys"]["country"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    weather_description = data["weather"][0]["description"]

    weather_report = (
        f"Погода в {city}, {country}:\n"
        f"🌡 Температура: {temp}°C\n"
        f"🤔 Ощущается как: {feels_like}°C\n"
        f"🌤 Описание: {weather_description.capitalize()}"
    )

    return weather_report
