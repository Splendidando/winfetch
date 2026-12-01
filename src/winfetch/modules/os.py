import platform


def get_arch() -> str:
    arch = platform.machine()

    return arch


def get_os() -> str:
    os_name = f"{platform.system()} {platform.release()}"

    return f"{os_name} {get_arch()}"
