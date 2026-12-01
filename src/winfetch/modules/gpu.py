import winreg


def get_gpus() -> list[str]:
    gpus = []
    base_path = (
        r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}"
    )
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base_path) as base_key:
            for i in range(10):
                try:
                    with winreg.OpenKey(base_key, f"{i:04d}") as subkey:
                        name, _ = winreg.QueryValueEx(subkey, "DriverDesc")
                        if name and name not in gpus:
                            gpus.append(name.strip())
                except OSError:
                    continue
    except OSError:
        pass
    return gpus or ["Unknown GPU"]
