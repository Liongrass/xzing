# X⚡ING

X⚡ING is a lightning-activated pedestrian crossing. Want to cross the road? Better have some sats!

## Prerequisites:

This guide and the code are optimized for Rasperry Pi OS (Bookworm).

## Installation:

`git clone https://github.com/Liongrass/xzing.git`

`cd xzing`

`python -m venv env`

`source env/bin/activate`

`pip install -r requirements.txt`

### DHT11 Barometer

To install and configure the DHT11 barometer, some extra configuration is necessary.

First, edit the firmware configuration:

`sudo nano /boot/firmware/config.txt`

At the very end, amend the following line. Don't forget to replace the GPIO with your own:

`dtoverlay=dht11,gpiopin=4`

Finally, reboot the device to activate the changes.

More information can be found in [DHT11.md](/docs/dht11.md)

## Run 21UP:

To run the machine, first copy the example configuration file.

`cp .env.example .env`

Most importantly, a valid LNbits URL and invoice key need to be set.
Variables pre-fixed with a `#` sign have defaults and do not need to be set.

`nano .env`

Run the machine:

`python main.py`

## Deploying as a service

To make the code run on startup and restart after a crash, we are using the PM2 utility.

### Install PM2

Prerequisites:

`sudo apt install git make build-essential`

`curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash`

`\. "$HOME/.nvm/nvm.sh"`

`nvm install 24`

`npm install -g pm2`

### Persist 21UP

`pm2 start /home/user/21UP/main.py --interpreter /home/user/21UP/env/bin/python --name 21UP --exp-backoff-restart-delay=100`

`pm2 startup`

This will give you a short command. Execute it to make 21UP run on startup.

Useful commands:

```
pm2 logs 21UP
pm2 list
pm2 monit
pm2 restart 21UP
```

### Further documentation

[E-ink display user manual](/docs/3.7inch_e-Paper_Specification.pdf)

[E-ink display circuit schema](/docs/3.7inch_e-Paper_Schematic.pdf)

[Display Guide](/docs/DISPLAY.md)

[Pin Inventory](/docs/pins.ods)
