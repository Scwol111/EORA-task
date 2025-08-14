""" Base class for LLM neuro API
"""
from abc import ABC, abstractmethod


class BaseNeuroApi(ABC):
    """Base abstract class for LLM neuro requests
    """
    @abstractmethod
    def get_answer(self, question: str) -> str:
        """Get answer from LLM by given user question

        Args:
            question (str): user question

        Returns:
            str: LLM answer
        """
