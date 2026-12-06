"""Device registry compatibility helpers for Velux."""

from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.device_registry import DeviceInfo

from .const import DOMAIN


def bridge_device_info(entry: ConfigEntry) -> dict:
    """Return compatible device registry bridge information."""
    if "via_device_id" in DeviceInfo.__annotations__:
        return {
            "via_device_id": entry.runtime_data["velux_bridge_device_id"]
        }

    return {
        "via_device": (DOMAIN, str(entry.unique_id))
    }
