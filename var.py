# Modules
from dotenv import load_dotenv
#import json
import logging
import os
import sys
#import time
#import traceback

##### VARIABLES #####

load_dotenv()

##### SYSTEM #####

debuglevel = os.getenv("DEBUG_LEVEL", "INFO")

file_handler = logging.FileHandler('robot.log')
stdout_handler = logging.StreamHandler(sys.stdout)
handlers = [file_handler, stdout_handler]

logging.basicConfig(handlers=handlers, format='%(asctime)s %(levelname)s - %(message)s', level=debuglevel)
logging.info(f"Setting debug level at {debuglevel}")

production = os.getenv("PRODUCTION", "True").lower() in ('true', '1', 't')

##### WEBSOCKETS #####

ws_switch = os.getenv("SWITCH")

##### PINS #####

pin_walk = int(os.getenv("PIN_WALK"))
pin_stop = int(os.getenv("PIN_STOP"))

##### SIGNAL #####

signal_length = int(os.getenv("SIGNAL_LENGTH", 5))
flash_length = int(os.getenv("FLASH_LENGTH", 10))