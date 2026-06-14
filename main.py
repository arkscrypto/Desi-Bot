import telebot
import google.generativeai as genai
from gtts import gTTS
import os

# Yahan apni API Key aur Token daalein
API_KEY = "AQ.Ab8RN6IdTMxGyNSWlnsTyt5W9vQVghklBpTT-Z5CumcJBNhppQ"
TOKEN = "8639396825:AAFtblmqZgFeTUloZsCqtPz2pEfUN8HDoE8"

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')
bot = telebot.TeleBot(TOKEN)

bot.delete_webhook()

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        response = model.generate_content(message.text)
        ans = response.text
        if "voice" in message.text.lower() or "sunao" in message.text.lower():
            tts = gTTS(text=ans, lang='hi')
            tts.save("resp.mp3")
            bot.send_voice(message.chat.id, open("resp.mp3", 'rb'))
        else:
            bot.reply_to(message, ans)
    except Exception as e:
        bot.reply_to(message, f"Error: {str(e)}")

bot.infinity_polling()

