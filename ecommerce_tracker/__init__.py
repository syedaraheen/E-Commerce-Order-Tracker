"""
E-Commerce Order Tracker Package
An intelligent e-commerce analytics application with natural language querying
"""

__version__ = "1.0.0"
__author__ = "E-Commerce Tracker Team"
__description__ = "AI-powered e-commerce analytics with natural language queries"

from .database import EcommerceDatabase
from .ai_agent import GeminiSQLAgent, QueryCache
from .cli_interface import EcommerceCLI
from .config import Config

__all__ = [
    'EcommerceDatabase',
    'GeminiSQLAgent', 
    'QueryCache',
    'EcommerceCLI',
    'Config'
]