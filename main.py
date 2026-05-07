from telebot import TeleBot

token = "8732442866:AAFT2L8gZ8Io5VVDKKzlGaoN1-YeRDUU2_s"

bot = TeleBot(token)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Welcome! I'm your bot.")

bot.polling()

