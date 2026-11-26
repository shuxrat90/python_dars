# -*- coding: utf-8 -*-
"""
Created on Sat Nov 21 12:24:34 2026

@author: ANVAR
"""

from transliterate import to_cyrillic, to_latin
import telebot

TOKEN = '8671285121:AAGR36TPwQuVzCuOhh4ZAJp1txpLmAtgu7g'
bot = telebot.TeleBot(TOKEN, parse_mode=None)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    javob =  "Assalomu alaykum, Xush kelibsiz!"
    javob += "\nMatn kiriting:"
    bot.reply_to(message, javob)
    
    
@bot.message_handler(func=lambda message: True) 
def ech_all(message):
    msg = message.text
    javob = lambda msg: to_cyrillic(msg) if msg.isascii() else to_latin(msg)
    bot.reply_to(message, javob(msg))        

bot.polling()  

    
# @bot.message_handler(func=lambda message: True) 
# def ech_all(message):
#     msg = message.text
#     if msg.isascii():
#         javob = to_cyrillic(msg)
#     else:
#         javob = to_latin(msg)        
    
#     bot.reply_to(message, javob)       

    
  





# matn = input("Matn kiriting:")

# if matn.isascii():
#     print(to_cyrillic(matn))
# else:
#     print(to_latin(matn))
    