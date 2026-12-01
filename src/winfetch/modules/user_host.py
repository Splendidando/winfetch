import getpass
import platform


def get_user_host() -> str:
    user = getpass.getuser()
    hostname = platform.node()
    return f"{user}@{hostname}"
