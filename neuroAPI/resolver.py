""" Resolver for all neuro api by config
"""
import os
from configparser import ConfigParser

from neuroAPI.base import BaseNeuroApi
from neuroAPI.gigachat import GigaChatApi

def resolve_neuro_api(config: ConfigParser) -> BaseNeuroApi:
    """Resolving what neuro api should be used by config file

    Args:
        config (ConfigParser): config file

    Raises:
        ValueError: raises if trying use unsupported/unknown api

    Returns:
        BaseNeuroApi: resolved API
    """
    match config.get('globals', 'neuro_api', vars=os.environ):
        case 'gigachat':
            return GigaChatApi(config)
        case _:
            raise ValueError('Unknown or unsupported neuro api. Please, use one of supported API')
