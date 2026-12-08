# type: ignore

import os
import time
import random
import requests
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont
from waveshare_epd import epd4in2_V2

print(f"\n==================== STARTING EPAPER DASHBOARD ({datetime.now().strftime('%H:%M:%S')}) ====================", flush=True)

font_path = os.path.join(os.path.dirname(os.path.realpath(__file__)), 'Font.ttc')

def get_ha(entity_id):
    token = os.environ.get("SUPERVISOR_TOKEN")
    if not token:
        mocks = {
            "weather.forecast_home": {"state": "Partly Cloudy", "attributes": {"temperature": 9.5}},
            "sensor.system_monitor_processor_temperature": {"state": f"{random.uniform(42, 48):.1f}"},
            "sensor.system_monitor_memory_usage": {"state": f"{random.uniform(54, 62):.1f}"},
            "sensor.system_monitor_uptime": {"state": "3d 14h"},
        }
        return mocks.get(entity_id, {"state": "N/A", "attributes": {}})

    headers = {"Authorization": f"Bearer {token}"}
    try:
        data = requests.get(f"http://supervisor/core/api/states/{entity_id}", headers=headers, timeout=5).json()
        if "state" not in data:
            print(f"Warning: {entity_id} returned: {data}", flush=True)
        return data
    except Exception as e:
        print(f"Error fetching {entity_id}: {e}", flush=True)
        return {"state": "Err", "attributes": {}}

def draw_screen(epd):
    epd.init()
    img = Image.new('1', (400, 300), 255)
    draw = ImageDraw.Draw(img)

    f_big = ImageFont.truetype(font_path, 38)
    f_med = ImageFont.truetype(font_path, 24)
    f_sml = ImageFont.truetype(font_path, 16)

    now = datetime.now()
    weather = get_ha("weather.forecast_home")
    cond = weather.get("state", "N/A").title()
    out_temp = weather.get("attributes", {}).get("temperature", "--")
    cpu_temp = get_ha("sensor.system_monitor_processor_temperature").get("state", "N/A")
    ram = get_ha("sensor.system_monitor_memory_usage").get("state", "N/A")
    uptime = get_ha("sensor.system_monitor_uptime").get("state", "N/A")

    # Day & Weather
    draw.text((15, 10), now.strftime("%A, %d %b"), font=f_big, fill=0)
    draw.text((15, 58), f"{cond}  |  {out_temp}°C", font=f_med, fill=0)
    draw.line((10, 95, 390, 95), fill=0, width=2)

    # Stats
    draw.text((15, 110), f"CPU Temp:  {cpu_temp}°C", font=f_med, fill=0)
    draw.text((15, 150), f"RAM Used:  {ram}%", font=f_med, fill=0)
    draw.text((15, 190), f"Uptime:      {uptime}", font=f_med, fill=0)

    # Last Updated
    draw.line((10, 250, 390, 250), fill=0, width=2)
    draw.text((15, 265), f"Updated: {now.strftime('%H:%M:%S')}", font=f_sml, fill=0)

    epd.display(epd.getbuffer(img))
    epd.sleep()
    print(f"Screen updated at {now.strftime('%H:%M:%S')}", flush=True)

epd = epd4in2_V2.EPD()
while True:
    draw_screen(epd)
    time.sleep(60)
