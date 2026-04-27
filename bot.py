import telebot
import time
import os

bot = telebot.TeleBot(os.getenv("8756066149:AAF19m1Af1ZHhJxCmEsZMjMGb1wem56Rrqk"))

@bot.message_handler(commands=['site', 'website'])
def site(message):
    bot.send_message(message.chat.id, "https://itproger.com")

@bot.message_handler(commands=['start', 'main', 'hello'])
def main(message):
    bot.send_message(
        message.chat.id,
        f'привет, {message.from_user.first_name} {message.from_user.last_name or ""}'
    )

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.send_message(message.chat.id, "<b>Help</b>", parse_mode='html')

@bot.message_handler()
def info(message):
    if message.text == 'привет':
        bot.send_message(
            message.chat.id,
            f'привет, {message.from_user.first_name} {message.from_user.last_name or ""}'
        )
    elif message.text and message.text.lower() == 'id':
        bot.reply_to(message, f'ID: {message.from_user.id}')


while True:
    try:
        bot.polling(none_stop=True)
    except Exception as e:
        print(e)
        time.sleep(5)
