# Modules
import asyncio
import logging

# Functions and variables
#from display import check_display, initialize, shutdown
#from lnbits import define_switch, get_setup_method, get_switches
from payments import listener, shutdown
#from screens import make_idlescreen
from walk import initialize

####### MAIN ########

# The main function is run, showing the idle screen and waiting for incoming payments

async def main():
	try:
		logging.info("Starting X⚡ING")
		initialize()
		await listener()

	except KeyboardInterrupt:
		shutdown()

asyncio.run(main())