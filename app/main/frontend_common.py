import platform as py_platform
from flask import render_template

from .session_parser import (
    active_brew_sessions,
    active_ferm_sessions,
    active_iSpindel_sessions,
    active_tilt_sessions,
    active_still_sessions,
)


def get_system_info():
    """Return safe system info cross-platform"""
    try:
        system = py_platform.system()

        if system == "Windows":
            return f"Windows {py_platform.version()}"

        elif system == "Darwin":
            return f"macOS {py_platform.mac_ver()[0]}"

        elif system == "Linux":
            try:
                with open("/etc/os-release", "r") as f:
                    return f.read()
            except Exception:
                return "Linux (unknown distro)"

        else:
            return system

    except Exception:
        return "Unknown System"


# store once (cached)
system_info = get_system_info()


def platform_name():
    system = py_platform.system()

    if system == "Windows":
        return "Windows"
    elif system == "Darwin":
        return "MacOS"
    elif system == "Linux":
        return "RaspberryPi/Linux"
    else:
        return "unknown"


platform_info = platform_name()


def render_template_with_defaults(template, **kwargs):
    return render_template(template, platform=platform_info, **kwargs)


def active_session(uid):
    if uid in active_brew_sessions:
        return active_brew_sessions[uid]
    elif uid in active_ferm_sessions:
        return active_ferm_sessions[uid]
    elif uid in active_iSpindel_sessions:
        return active_iSpindel_sessions[uid]
    elif uid in active_tilt_sessions:
        return active_tilt_sessions[uid]
    elif uid in active_still_sessions:
        return active_still_sessions[uid]

    return None