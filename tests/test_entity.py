"""Tests for the entity base class."""

from typing import TYPE_CHECKING

from homeassistant.const import CONF_PORT
from homeassistant.helpers.device_registry import DeviceInfo

from custom_components.pima_force import PimaForceRuntimeData
from custom_components.pima_force.const import (
    DEFAULT_LISTENING_PORT,
    DOMAIN,
)
from custom_components.pima_force.coordinator import PimaForceDataUpdateCoordinator
from custom_components.pima_force.entity import PimaForceEntity
from tests.common import MockConfigEntry

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant


async def test_entity_device_info(hass: HomeAssistant) -> None:
    """Test device info on the base entity."""
    config_entry = MockConfigEntry(
        domain=DOMAIN,
        options={CONF_PORT: DEFAULT_LISTENING_PORT},
    )
    config_entry.runtime_data = PimaForceRuntimeData(
        PimaForceDataUpdateCoordinator(hass, config_entry)
    )

    entity = PimaForceEntity(config_entry)

    # Compare whole objects: DeviceInfo is a TypedDict in older Home Assistant
    # versions and a dataclass (whose mapping access is deprecated) in newer ones.
    assert entity.device_info == DeviceInfo(
        translation_key="default",
        manufacturer="Pima",
        model="Force",
        identifiers={(DOMAIN, config_entry.entry_id)},
    )
