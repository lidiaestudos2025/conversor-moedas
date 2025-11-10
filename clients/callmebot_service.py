import requests
from urllib.parse import quote

class CallMeBot:

    def __init__(self):
        self.__base_url = 'https://api.callmebot.com/whatsapp.php'
        self.__api_key = '8803454'


    def send_message(self, message):
        text = quote(message)
        response = requests.get(
            url=f'{self.__base_url}?phone=558695953237&text={text}&apikey={self.__api_key}'
            )
        return response.text