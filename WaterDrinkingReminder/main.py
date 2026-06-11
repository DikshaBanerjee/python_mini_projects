import time;
from plyer import notification;

def water_reminder():
    while True:
        notification.notify(
            title = "Water Drinking Reminder",
            message = "It's time to drink water! Stay hydrated for better health.",
            timeout = 10
        );
        time.sleep(3600); # Remind every hour

water_reminder();