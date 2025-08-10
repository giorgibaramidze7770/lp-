import telebot
from telebot import types
import math
import os

TOKEN = os.getenv("BOT_TOKEN")  # Токен берём из переменной окружения Railway
bot = telebot.TeleBot(TOKEN)

# Храним текущее выражение пользователя
user_expressions = {}

# Создание клавиатуры
def get_keyboard():
    markup = types.InlineKeyboardMarkup(row_width=4)
    buttons = [
        ('7', '7'), ('8', '8'), ('9', '9'), ('/', '/'),
        ('4', '4'), ('5', '5'), ('6', '6'), ('*', '*'),
        ('1', '1'), ('2', '2'), ('3', '3'), ('-', '-'),
        ('0', '0'), ('.', '.'), ('xʸ', '**'), ('+', '+'),
        ('√', 'sqrt'), ('C', 'C'), ('=', '=')
    ]
    row = []
    for text, data in buttons:
        row.append(types.InlineKeyboardButton(text, callback_data=data))
        if len(row) == 4:
            markup.row(*row)
            row = []
    if row:
        markup.row(*row)
    return markup

# /start
@bot.message_handler(commands=['start'])
def start(message):
    user_expressions[message.chat.id] = ""
    bot.send_message(
        message.chat.id,
        "📱 *Калькулятор запущен!*\n\nНажимай кнопки ниже:",
        parse_mode="Markdown",
        reply_markup=get_keyboard()
    )

# Обработка кнопок
@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    chat_id = call.message.chat.id
    data = call.data

    if chat_id not in user_expressions:
        user_expressions[chat_id] = ""

    if data == 'C':
        user_expressions[chat_id] = ""
    elif data == '=':
        try:
            expression = user_expressions[chat_id]
            result = str(eval(expression))
            user_expressions[chat_id] = result
        except Exception:
            result = "❌ Ошибка"
            user_expressions[chat_id] = ""
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=call.message.message_id,
            text=f"Результат: {result}",
            reply_markup=get_keyboard()
        )
        return
    elif data == 'sqrt':
        try:
            if user_expressions[chat_id]:
                value = float(eval(user_expressions[chat_id]))
                result = math.sqrt(value)
                user_expressions[chat_id] = str(result)
            else:
                user_expressions[chat_id] = ""
        except Exception:
            user_expressions[chat_id] = ""
    else:
        user_expressions[chat_id] += data

    bot.edit_message_text(
        chat_id=chat_id,
        message_id=call.message.message_id,
        text=f"📟 {user_expressions[chat_id] or '0'}",
        reply_markup=get_keyboard()
    )

bot.polling(none_stop=True)
