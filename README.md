# SmartHome Dashboard

This is a cheap Smarthome Controller and Dashboard. It originally was going to be something else. See [old README](old/README_old.md). However it could also seperately function as a web reader (however booting through pi os not haos).

Redesigned to fit in a $65 budget. (again see [old README](old/README_old.md), as it was originally meant to be much more featured, but only got funding for $65, instead of the full $100 so had to adapt). Was also originally also going to run the Eink screen directly off another esp32, but that seems too basic especially with ESPhome, so I'm planning to stick with just the pi running haos and try to make an add on for it. (means a whole docker build etc)

## The PCB

There is also a PCB in the /hardware folder. It is fairly redundant, as mainly just connects the Pi GPIO's and a temp sensor via I2C.

![pcb](images/pcb.png)

![schematic](images/schematic_v2.png)

![PCB layout with routing](images/routing.png)

## The Code

### The Code.

If it is being run on Pi OS, then only the python files are needed - though he correct unedited driver may also be needed.

Currently it shows the date, and readings from the Pi, but could easily be changed to show other sensor values.

### The HAOS add-on.

So the way it's structured, the files in main need to be put into the local_apps folder in home assistant under the epaper_dashboard directory.

Similarly the files in main need to go in an epaper_dashboard directory, but this time in the share directory. This is so the code can be easily updated without a long recompile of the docker dependencies.

### How to use the HAOS add-on

Once the files have been moved to the correct places, the app should appear in the install apps page in home assistant under Local Apps. Then you just click install and it should work.

## Parts

![Rpi3b](images/rpi3b.jpg)

It uses a Pi 3B, as it is the cheapest supported Pi for Home Assistant. And it is also still a fairly good SBC. Have gone with a Netac 64gb Micro SD card from Amazon, so I'm certain its not a fake, but any decent size Micro SD card would work - I think HAOS calls for 32gb+. Have also picked up a Wifi Dongle, as the downside of the Pi 3B is that it has absolutely rubbish built in Wifi.

![eink](images/eink.png)

It uses a 4.2" WeAct Epaper screen to show data whilst using minimal power and overhead on the Pi. I will probably code a docker addon to display this data directly from the SPI pins on the Pi.

## BOM



| Item | Description | Price ($) | Link |
| :--- | :--- | :--- | :--- |
| RPi 3b | Controlling Everything | 26.20 | [CeX](https://webuy.com) |
| Shipping | CeX flat fee of £2.95 | 3.86 | |
| | | | |
| Micro SD Card | Storing the OS | 13.77 | [Amazon](https://amazon.co.uk) |
| | | | |
| Eink screen | Show data | 13.26 | [AliExpress](https://aliexpress.com) |
| Wifi Dongle | Let the Pi connect to the internet | 5.02 | [AliExpress](https://aliexpress.com) |
| Shipping | was cheaper to buy a non choice screen + shipping than choice | 4.43 | |
| | | | |

| **Total** | Slightly over - but the Pi is rembursed anyway | **66.54** | |


Somehow doesnt add up either, as I paid $22.18 for the Aliexpress things, and yet it adds to $22.71 here. But it matches the invoices.

Also turned out the WiFi dongle wasn't actually driver free - even though it very clearly said it was, so wouldnt work on the Pi. fun times.
