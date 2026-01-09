# src/logger.py
import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logger():
    log_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    
    # bot.log file handler
    log_file = 'bot.log'
    log_handler = RotatingFileHandler(log_file, maxBytes=10*1024*1024, backupCount=5)
    log_handler.setFormatter(log_formatter)
    
    logger = logging.getLogger('binance_bot')
    logger.setLevel(logging.INFO)
    logger.addHandler(log_handler)
    
    # Console pe bhi print karega
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(log_formatter)
    logger.addHandler(console_handler)
    
    return logger

# Test karne ke liye
if __name__ == "__main__":
    logger = setup_logger()
    logger.info("Logger setup complete - Test log")
    print("Check bot.log file in root folder!")