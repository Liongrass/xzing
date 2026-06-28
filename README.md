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

## Run X⚡ING:

To run the machine, first copy the example configuration file.

`cp .env.example .env`

Most importantly, a valid LNbits Bitcoin Switch device key needs to be set.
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

`pm2 start /home/$USER/xzing/main.py --interpreter /home/$USER/xzing/env/bin/python --name xzing --exp-backoff-restart-delay=100`

`pm2 startup`

This will give you a short command. Execute it to make X⚡ING run on startup.

Useful commands:

```
pm2 logs xzing
pm2 list
pm2 monit
pm2 restart xzing
```
