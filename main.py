import telebot, random, os
bot = telebot.TeleBot("свой токен")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я эко бот. Я умею отправлять картинки про мусор. У меня есть команды: /musor, /recycling и /article.")

@bot.message_handler(commands=['musor'])
def send_welcome(message):
    imadge = random.choice(os.listdir('загрезнение природы/musor'))
    with open(f'загрезнение природы/musor/{imadge}', 'rb') as f:
        bot.send_photo(message.chat.id, f)

@bot.message_handler(commands=['recycling'])
def send_recycling(message):
    imadge = random.choice(os.listdir('загрезнение природы/iz_musora'))
    with open(f'загрезнение природы/iz_musora/{imadge}', 'rb') as f:
        bot.send_photo(message.chat.id, f)

@bot.message_handler(commands=['article'])
def send_articles(message):
    article = random.choice(['https://moluch.ru/keywords/Экология/',
                            'https://www.cian.ru/stati-razdelnyj-sbor-musora-prostye-sovety-kak-nachat-uzhe-segodnja-339544/',
                            'https://moya-planeta.ru/travel/view/sortirovka_musora'])
    bot.reply_to(message, article)

bot.polling()
