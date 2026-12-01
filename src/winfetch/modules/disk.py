import psutil


def get_disk(drive: str = "C:\\") -> str:
    try:
        usage = psutil.disk_usage(drive)
        used_gb = usage.used / (1024**3)
        total_gb = usage.total / (1024**3)
        return f"{used_gb:.1f} GiB / {total_gb:.1f} GiB ({usage.percent}%)"
    except OSError:
        return "Unknown"
