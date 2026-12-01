import psutil


def get_battery() -> str | None:
    battery = psutil.sensors_battery()
    if battery is None:
        return None

    status = "Charging" if battery.power_plugged else "Discharging"
    return f"{round(battery.percent)}% ({status})"
