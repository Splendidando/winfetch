import winreg


def get_host() -> str:
    try:
        with winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"HARDWARE\DESCRIPTION\System\BIOS",
        ) as key:
            product, _ = winreg.QueryValueEx(key, "SystemProductName")
            return f"{product.strip()}".strip()
    except OSError:
        return "Unknown Host"
