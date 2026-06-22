"""
Configuration settings for TESRECO Intern Management Portal.
"""

import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

DATABASE = os.path.join(BASE_DIR, 'interns.db')
CSV_FILE = os.path.join(BASE_DIR, 'data', 'interns.csv')
LOG_FILE = os.path.join(BASE_DIR, 'tesreco.log')
SECRET_KEY = 'tesreco-secret-key-2026'
DEBUG = True
