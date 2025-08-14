""" API class for work with GigaChat
"""
import os
import uuid
import time
import json
from configparser import ConfigParser

import requests
from neuroAPI.base import BaseNeuroApi

class GigaChatApi(BaseNeuroApi):
    """Class for gigachat LLM requests
    """
    # class constants
    section = 'gigachat'
    api_key: str
    base_url: str
    auth_url: str
    request_timeout: int
    scope: str
    model: str
    system_message: str

    # class variables
    access_token: str
    token_expires_at: int
    last_request_uuid: str

    def __init__(self, config: ConfigParser) -> None:
        super().__init__()
        self.api_key = config.get('globals', 'api_key', vars=os.environ)
        self.auth_url = config.get(self.section, 'auth_url', vars=os.environ)
        self.base_url = config.get(self.section, 'base_url', vars=os.environ)
        self.request_timeout = config.getint(self.section, 'request_timeout', vars=os.environ)
        self.scope = config.get(self.section, 'scope', vars=os.environ)
        self.model = config.get(self.section, 'model', vars=os.environ)
        self.token_expires_at = 0

        with open(config.get('globals', 'links_file', vars=os.environ), 'r', encoding='utf-8') as file:
            links = ' '.join(file.readlines())
            self.system_message = f'Ты продаешь услуги компании EORA. Используй данные из этих ссылок {links} и предоставь ссылки, из которых ты брал информацию'

    def __create_uuid(self) -> str:
        """Create request uuid and save it

        Returns:
            str: created uuid
        """
        self.last_request_uuid = str(uuid.uuid4())
        return self.last_request_uuid

    def __get_access_token(self) -> None:
        """Requesting access token from gigachat api

        Raises:
            ValueError: raises if request failed
        """
        if time.time() >= self.token_expires_at:
            payload = f'scope={self.scope}'
            headers = {
                'RqUID': self.__create_uuid(),
                'Content-Type': 'application/x-www-form-urlencoded',
                'Authorization': f'Bearer {self.api_key}'
            }

            result = requests.post(self.auth_url, data=payload, headers=headers,
                                   timeout=self.request_timeout, verify=False)

            if not result.ok:
                raise ValueError(result.text)
            data = result.json()
            self.access_token = data['access_token']
            self.token_expires_at = data['expires_at']

    def get_answer(self, question: str) -> str:
        self.__get_access_token()

        payload = json.dumps({
            "model": self.model,
            "stream": False,
            "update_interval": 0,
            "messages": [
                {
                "role": "system",
                "content": self.system_message
                },
                {
                "role": "user",
                "content": question
                }
            ]
        })
        headers = {
            'Content-Type': 'application/json',
            'X-Request-ID': self.__create_uuid(),
            'Authorization': f'Bearer {self.access_token}'
        }

        response = requests.post(self.base_url, data=payload, headers=headers,
                                 timeout=self.request_timeout, verify=False)

        if not response.ok:
            raise ValueError(response.text)

        return " ".join([i['message']['content'] for i in response.json()['choices']])
