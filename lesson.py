import telebot

bot = telebot.TeleBot('8586969262:AAE_KobD4jdxFMCUHetiu5ijnxdy4YIQwvE')

@bot.message_handler(commands=['start'])
def main(message):
    bot.send_message(message.chat.id, f'Привет {message.from_user.first_name}, добро пожаловaть в мой бот\n если хочешь узнать о себе то /help ')

@bot.message_handler(commands=['help'])
def main(message):
    bot.send_message(message.chat.id, f'привет{message.chat}')





bot.polling(non_stop=True)