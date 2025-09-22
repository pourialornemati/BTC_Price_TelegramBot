import telebot
import requests
import json
import os

# Bot token from BotFather
API_TOKEN = os.environ.get("API_TOKEN")
bot = telebot.TeleBot(API_TOKEN)


# Bitcoin price retrieval class
class CryptoPrice:
    @staticmethod
    def btc_price():
        try:
            r = requests.get('https://min-api.cryptocompare.com/data/price?fsym=BTC&tsyms=USD')
            data = json.loads(r.text)
            return float(data["USD"])
        except Exception:
            return None

# Variable to store the previous price
previous_price = None

@bot.message_handler(commands=['start', 'help'])
def welcome(message):
    bot.reply_to(message, "Hi! To get the real-time Bitcoin price, just type the command /btc.")

@bot.message_handler(commands=['btc'])
def send_btc_price(message):
    global previous_price
    current_price = CryptoPrice.btc_price()

    if current_price is None:
        bot.reply_to(message, "❌ Failed to retrieve Bitcoin price")
        return

    # Comparison with the previous price
    if previous_price is None:
        trend = "⚫"  # First Time
    elif current_price > previous_price:
        trend = "🔺"  # Increase
    elif current_price < previous_price:
        trend = "🔻"  # Decrease
    else:
        trend = "🔸"  # Unchanged

    previous_price = current_price  # Update

    reply = f"{trend} Bitcoin Price: $ {current_price:,.2f}"
    bot.reply_to(message, reply)

bot.polling()