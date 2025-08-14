""" main application file
"""
from configparser import ConfigParser

from fastapi import FastAPI, Depends, HTTPException, Header, status

from neuroAPI.resolver import resolve_neuro_api

config = ConfigParser()
config.read('config.ini')

neuro_api = resolve_neuro_api(config)

app = FastAPI(title='EORA GigaChat test task API', description='Task for EORA company')

@app.get('/get_answer')
def get_neuro_answer(question: str) -> str:
    """Get answer from neuro model

    Args:
        question (str): user question

    Returns:
        str: neuro model answer
    """
    try:
        return neuro_api.get_answer(question)
    except ValueError as e:
        raise HTTPException(500, ' '.join(e.args))
