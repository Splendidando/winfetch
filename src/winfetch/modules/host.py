import winreg


def get_host() -> str:
    try:
        with winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"HARDWARE\DESCRIPTION\System\BIOS",
        ) as key:
            manufacturer, _ = winreg.QueryValueEx(key, "SystemManufacturer")
            product, _ = winreg.QueryValueEx(key, "SystemProductName")
            return f"{manufacturer.strip()} {product.strip()}".strip()
    except OSError:
        return "Unknown Host"
