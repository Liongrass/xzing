# Modules
import logging
from gpiozero import OutputDevice
from time import sleep

# Functions and variables
from var import flash_length, pin_stop, pin_walk, production, signal_length

cycles = 10

walk = 5
flash_pause = 0.5

pinOut1 = 6 #Channel @
pinOut2 = 5 #Channel 1
walk_signal = OutputDevice(pin_walk, active_high=production, initial_value=False)
stop_signal = OutputDevice(pin_stop, active_high=production, initial_value=False)


#pin 5
#pin 13

def trigger():
	device1.on()
	print(f"waiting {walk}s")
	sleep(walk)
	device1.off()
	print(f"ONE done")
	flash()
	device2.on()
	print(f"waiting {walk}s")
	sleep(walk)
	device2.off()
	device1.on()
	print(f"waiting {walk}s")
	sleep(walk)
	device1.off()
	print(f"ONE done")
	flash()


def flash():
	logging.info("STOP is flashing")
	for i in range(flash_length):
		stop_signal.on()
		logging.debug("STOP on")
		sleep(flash_pause)
		stop_signal.off()
		logging.debug("STOP on")
		sleep(flash_pause)


def initialize():
	stop_signal.on()
	logging.debug("STOP showing")
	cycle()


def cycle():
	stop_signal.off()
	logging.debug("STOP not showing")
	walk_signal.on()
	logging.info(f"WALK showing for {signal_length}")
	sleep(signal_length)
	walk_signal.off()
	logging.debug("WALK not showing")
	flash()
	stop_signal.on()
	logging.debug("STOP showing")