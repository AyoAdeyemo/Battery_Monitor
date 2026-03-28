import psutil
import time
from plyer import notification
import winsound

ALERT_LEVEL = 95   # Alert when battery reaches 95%

def battery_monitor():

    while True:

        battery = psutil.sensors_battery()

        if battery is None:
            print("Battery information not available.")
            return

        percent = battery.percent
        plugged = battery.power_plugged

        print(f"Battery: {percent}% | Plugged in: {plugged}")

        if percent >= ALERT_LEVEL and plugged:

            notification.notify(
                title="Battery Full",
                message="Battery is almost full. Please unplug your charger.",
                timeout=10
            )

            # Play alert sound
            winsound.Beep(1000, 1000)

            time.sleep(300)  # wait 5 minutes before checking again

        time.sleep(60)  # check every minute


if __name__ == "__main__":
    battery_monitor()