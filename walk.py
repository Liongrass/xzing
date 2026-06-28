# Modules
import logging
from gpiozero import OutputDevice
from time import sleep

# Functions and variables
from var import flash_length, pin_stop, pin_walk, production, signal_length

flash_pause = 0.5

walk_signal = OutputDevice(pin_walk, active_high=production, initial_value=False)
stop_signal = OutputDevice(pin_stop, active_high=production, initial_value=False)


def flash():
	logging.info("STOP is flashing for {flash_length}s")
	for i in range(flash_length):
		stop_signal.on()
		logging.debug(f"STOP on {i}")
		sleep(flash_pause)
		stop_signal.off()
		logging.debug("STOP off")
		sleep(flash_pause)


def initialize():
	stop_signal.on()
	logging.debug("Initializing. STOP showing for 1s")
	sleep(1)
	cycle()


def cycle():
	stop_signal.off()
	logging.debug("STOP not showing")
	walk_signal.on()
	logging.info(f"WALK showing for {signal_length}s")
	sleep(signal_length)
	walk_signal.off()
	logging.debug("WALK not showing")
	flash()
	stop_signal.on()
	logging.debug("STOP showing")