# Telegram Bot - Send Text

This project allows you to send messages to a Telegram chat, group, or channel using Python.

## Features
- Send messages to a **private chat, group, or channel**.  
- Supports **Markdown formatting** in messages.  
- Easy-to-use Python function: `telegram_bot_sendtext(bot_message="Your message")`.  
- Prints the **response from Telegram API** to confirm the message was sent.  

## Requirements
1. **Telegram Bot**  
   - Create a bot using [BotFather](https://core.telegram.org/bots#6-botfather) on Telegram.  
   - Obtain your **bot token**.  
   - **Important:** The user must **start the bot** in Telegram at least once before it can receive messages.

2. **Telegram Chat ID**  
   - Get the chat ID of the chat, group, or channel where you want to send messages.  

3. **Python**  
   - Make sure Python is installed (Python 3.6+ recommended).  

## Usage

```python
import requests
import json

def telegram_bot_sendtext(bot_message):
    BOT_TOKEN = 'YOUR_BOT_TOKEN'
    CHAT_ID = 'YOUR_CHAT_ID'
    send_text = 'https://api.telegram.org/bot' + BOT_TOKEN + \
                '/sendMessage?chat_id=' + CHAT_ID + \
                '&parse_mode=Markdown&text=' + bot_message

    response = requests.get(send_text)
    print(response.json())

    return response.json()

# Send a test message
telegram_bot_sendtext(bot_message="This is a test message from Python")
