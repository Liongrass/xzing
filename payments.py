# Modules
import asyncio
import logging
import websockets
from time import sleep

# Functions and variables
from walk import cycle
from var import ws_switch

####### VARIABLES ########


async def listener():
    logging.info(f"Listening on {ws_switch}")

async def listener():
    while True:
        async with websockets.connect(ws_switch) as websocket:
            logging.info(f"Connected to {ws_switch}. Listening for incoming payments.")
            try:
                response_str = await websocket.recv()
                logging.debug(f"Incoming message: {response_str}")
                logging.info("Payment received! Triggering the robot.")
                cycle()
            except websockets.exceptions.ConnectionClosed as e:
                logging.debug(f"Connection closed: {e}")
                initialize()
                make_errorscreen()
                sleep(suceess_screen_expiry)
            except websockets.exceptions.InvalidStatus as e:
                logging.debug(f"Failed to make connection: {e}")
                initialize()
                make_errorscreen()
                sleep(suceess_screen_expiry)
            except asyncio.CancelledError:
                shutdown()


def shutdown():
    exit()