# SmartHome Dashboard

This is a cheap Smarthome Controller and Dashboard. It originally was going to be something else. See [old README](old/README_old.md). However it could also seperately function as a web reader (however booting through pi os not haos).

Redesigned to fit in a $65 budget. (again see [old README](old/README_old.md), as it was originally meant to be much more featured, but only got funding for $65, instead of the full $100 so had to adapt). Was also originally also going to run the Eink screen directly off the Pi, but it seems much easier to just find another ESP32 and do it off that, so I am temporarily taking that path. In the future will probably redesign to be a much better seperate low power display. 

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
| Shipping | was cheaper to buy a non choice screen + shipping than choice | 4.43 | |
| Wifi Dongle | Let the Pi connect to the internet | 5.02 | [AliExpress](https://aliexpress.com) |
| | | | |
| **Total** | Slightly over - but the Pi is rembursed anyway | **66.54** | |


Somehow doesnt add up either, as I paid $22.18 for the Aliexpress things, and yet it adds to $22.71 here. But it matches the invoices.

Will also need an ESP32 if you want to follow this repository, as I decided after ordering things it was easier.

### If you are bored enough to try Eink directly on the Pi

Was looking at it and whilst I'm fine editing the boot configuration, it got to the step where I would have to edit a lightweight linux base, add in the python dependencies, find a lightweight screen library that would work, all whilst ideally taking up as little memory as possible.

So whilst its possible, I don't have the time currently. And to be honest, a seperate battery powered Eink display could be more useful.

But saying that, with the program extension, and having Christmas holidays... It is very tempting to see quite how hard it would be to do.
