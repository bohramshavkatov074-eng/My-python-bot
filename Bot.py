import telebot
from telebot import types

TOKEN = "8869004610:AAFWxS8IKwCnp5_DVFhIA7doLmQ2ojv18co"

CHANNELS = [
    "@rasmkanal17",
    "@fcmobiletip"
]

bot = telebot.TeleBot(TOKEN)


def check_sub(user_id):
    for channel in CHANNELS:
        try:
            member = bot.get_chat_member(channel, user_id)
            if member.status not in ["member", "administrator", "creator"]:
                return False
        except:
            return False
    return True


@bot.message_handler(commands=["start"])
def start(message):
    if check_sub(message.from_user.id):
        bot.send_message(
            message.chat.id,
            "✅ Xush kelibsiz! Siz ikkala kanalga ham obuna bo'lgansiz."
        )
    else:
        markup = types.InlineKeyboardMarkup(row_width=1)

        markup.add(
            types.InlineKeyboardButton(
                "📢 1-kanal",
                url="https://t.me/kanal1"
            )
        )

        markup.add(
            types.InlineKeyboardButton(
                "📢 2-kanal",
                url="https://t.me/kanal2"
            )
        )

        markup.add(
            types.InlineKeyboardButton(
                "✅ Tekshirish",
                callback_data="check"
            )
        )

        bot.send_message(
            message.chat.id,
            "❌ Botdan foydalanish uchun quyidagi ikkala kanalga ham obuna bo'ling.",
            reply_markup=markup
        )


@bot.callback_query_handler(func=lambda call: call.data == "check")
def check(call):
    if check_sub(call.from_user.id):
        bot.edit_message_text(
            "✅ Rahmat! Obunangiz tasdiqlandi.",
            call.message.chat.id,
            call.message.message_id
        )
    else:
        bot.answer_callback_query(
            call.id,
            "❌ Siz hali ikkala kanalga ham obuna bo'lmagansiz!",
            show_alert=True
        )


bot.infinity_polling()
