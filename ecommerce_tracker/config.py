"""
Configuration module for E-Commerce Order Tracker
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration"""
    
    # API Configuration
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    
    # Database Configuration
    DATABASE_PATH = os.getenv('DATABASE_PATH', 'ecommerce_tracker.db')
    
    # Cache Configuration
    CACHE_SIZE = int(os.getenv('CACHE_SIZE', '100'))
    
    # Application Settings
    APP_NAME = os.getenv('APP_NAME', 'E-Commerce Order Tracker')
    APP_VERSION = os.getenv('APP_VERSION', '1.0.0')
    
    # Data paths
    DATA_DIR = os.getenv('DATA_DIR', '../Ecommerce_Dataset')
    
    @classmethod
    def validate(cls):
        """Validate configuration"""
        if not cls.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is required. Please set it in your .env file.")
        
        return True