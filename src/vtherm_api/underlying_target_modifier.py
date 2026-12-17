"""Underlying target modifier contract.

An ``over_climate`` thermostat computes one regulated temperature and sends it
to each of its underlying climate entities, after adding, when it is
configured, the offset between the temperature of the device and the
temperature of the room. This module defines the contract that lets a feature
manager provided by a plugin adjust the target of each underlying climate
before it is sent, for example to compensate a bias of one device.

:class:`~vtherm_api.setpoint_modifier.InterfaceSetpointModifier` acts on the
single regulated temperature, before the device offset. This contract acts
after it, once per underlying climate.

The contract is optional. It lives in a dedicated protocol,
:class:`InterfaceUnderlyingTargetModifier`, next to the unchanged
:class:`InterfaceFeatureManager`. A feature manager that does not implement it
keeps satisfying :class:`InterfaceFeatureManager`; the core detects the
capability with ``hasattr(manager, "adjust_underlying_target")``.

Rules of the contract:

* The core calls the method only on a feature manager whose ``is_configured``
  is True, in the order of the names of their factories (alphabetical), as
  returned by ``VThermAPI.get_feature_manager_factories()``.
* The method is called by an ``over_climate`` thermostat in heat or cool mode,
  each time it computes the regulated temperature, once for each initialized
  underlying climate: after the setpoint modifiers and the device temperature
  offset, and before the core rounds the result to ``regulation_step``, clamps
  it to the limits of the underlying, filters a change smaller than the
  regulation delta and sends it. It is not called while the thermostat is
  stopped and only computes the regulation without sending it.
* The method is a plain function, not a coroutine, and does no input or output.
* The managers form a chain. Each one receives in ``target`` the value left by
  the previous one; the first one receives the value of the core, which is also
  in ``requested_target``. Returning ``None`` keeps the value.
* An exception or an invalid value is logged, and the core goes on with the
  value it had before that manager.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, runtime_checkable


@dataclass(frozen=True, slots=True)
class UnderlyingTargetRequest:
    """Target temperature about to be sent to one underlying climate."""

    climate_entity_id: str
    target: float
    """Proposed target: the one of the core, or the one left by the previous manager."""
    requested_target: float
    """Target computed by the core: the regulated temperature plus the device offset, not rounded."""
    regulated_temperature: float
    """Regulated temperature of the thermostat, after the setpoint modifiers, without the device offset."""
    local_temperature: float | None
    """Temperature read from the device, None when the device does not report one."""
    room_temperature: float | None
    """Temperature of the room, from the sensor of the VTherm, None when it is unknown."""
    regulation_step: float
    """Step the core rounds the result to."""
    command_cause: str | None
    """Cause of the command, the one given to the setpoint modifiers: None for a regular regulation."""


@runtime_checkable
class InterfaceUnderlyingTargetModifier(Protocol):
    """Optional feature manager extension adjusting the target of each underlying climate."""

    def adjust_underlying_target(self, request: UnderlyingTargetRequest) -> float | None:
        """Return the target to use, or None to keep ``request.target``."""
        ...
