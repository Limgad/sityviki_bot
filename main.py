import telebot
from telebot import types

bot = telebot.TeleBot('7932022889:AAEVrBb92xXvNcZa4MWaWeg_SLdirB2-0b0')

@bot.message_handler(commands=['start'])
def start(message):

    markup = types.ReplyKeyboaardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('2981')
    btn2 = types.KeyboardButton('2982')
    btn3 = types.KeyboardButton('2983')
    markup.add(btn1, btn2, btn3)
    bot.send_message(message.from_user.id, "Выберите свою группу")

bot.polling(non_stop=True, interval=0)
