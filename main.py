import requests
import json

def telegram_bot_sendtext(bot_message):
    BOT_TOKEN = 'YOUR_BOT_TOKEN'
    CHAT_ID = 'ANY_CHAT_ID'
    send_text = 'https://api.telegram.org/bot' + BOT_TOKEN + \
                '/sendMessage?chat_id=' + CHAT_ID + \
                '&parse_mode=Markdown&text=' + bot_message

    response = requests.get(send_text)
    print(response.json())

    return response.json()

# Example message with bold, italic, and code
message = "This is *bold*, this is _italic_, and this is `code`."
telegram_bot_sendtext(bot_message=message)
