"""Tests for the optional underlying target modifier contract."""

# pylint: disable=too-few-public-methods

from __future__ import annotations

import dataclasses
import inspect

import pytest

from src import vtherm_api
from src.vtherm_api.interfaces import InterfaceFeatureManager
from src.vtherm_api.underlying_target_modifier import InterfaceUnderlyingTargetModifier, UnderlyingTargetRequest


class PlainFeatureManager:
    """A feature manager which does not adjust the underlying targets."""

    name = "plain"


class DeviceBiasFeatureManager:
    """A feature manager for a device which regulates one degree above the target it receives."""

    name = "device_bias"

    def __init__(self) -> None:
        self.requests: list[UnderlyingTargetRequest] = []

    def adjust_underlying_target(self, request: UnderlyingTargetRequest) -> float | None:
        """Lower the target of the biased device."""
        self.requests.append(request)
        if request.climate_entity_id != "climate.biased":
            return None
        return request.target - 1.0


def _request(**overrides) -> UnderlyingTargetRequest:
    values = {
        "climate_entity_id": "climate.biased",
        "target": 22.3,
        "requested_target": 22.3,
        "regulated_temperature": 21.5,
        "local_temperature": 19.8,
        "room_temperature": 19.0,
        "regulation_step": 0.5,
        "command_cause": None,
    }
    values.update(overrides)
    return UnderlyingTargetRequest(**values)


def test_names_are_exported() -> None:
    assert vtherm_api.InterfaceUnderlyingTargetModifier is InterfaceUnderlyingTargetModifier
    assert vtherm_api.UnderlyingTargetRequest is UnderlyingTargetRequest
    assert "InterfaceUnderlyingTargetModifier" in vtherm_api.__all__
    assert "UnderlyingTargetRequest" in vtherm_api.__all__


def test_protocol_has_a_single_synchronous_method() -> None:
    assert set(InterfaceUnderlyingTargetModifier.__protocol_attrs__) == {"adjust_underlying_target"}
    method = InterfaceUnderlyingTargetModifier.adjust_underlying_target
    assert not inspect.iscoroutinefunction(method)
    assert list(inspect.signature(method).parameters) == ["self", "request"]


def test_feature_manager_protocol_is_unchanged() -> None:
    assert "adjust_underlying_target" not in InterfaceFeatureManager.__protocol_attrs__


def test_capability_is_detected_on_the_manager() -> None:
    assert isinstance(DeviceBiasFeatureManager(), InterfaceUnderlyingTargetModifier)
    assert hasattr(DeviceBiasFeatureManager(), "adjust_underlying_target")
    assert not isinstance(PlainFeatureManager(), InterfaceUnderlyingTargetModifier)
    assert not hasattr(PlainFeatureManager(), "adjust_underlying_target")


def test_request_is_frozen_and_uses_slots() -> None:
    request = _request()
    assert dataclasses.is_dataclass(request)
    assert hasattr(UnderlyingTargetRequest, "__slots__")
    assert not hasattr(request, "__dict__")
    with pytest.raises(dataclasses.FrozenInstanceError):
        request.target = 0.0  # type: ignore[misc]


def test_request_fields() -> None:
    assert [field.name for field in dataclasses.fields(UnderlyingTargetRequest)] == [
        "climate_entity_id",
        "target",
        "requested_target",
        "regulated_temperature",
        "local_temperature",
        "room_temperature",
        "regulation_step",
        "command_cause",
    ]
    assert all(field.default is dataclasses.MISSING for field in dataclasses.fields(UnderlyingTargetRequest))


def test_manager_receives_the_request_passed_by_the_core() -> None:
    manager = DeviceBiasFeatureManager()
    request = _request()

    assert manager.adjust_underlying_target(request) == pytest.approx(21.3)
    assert manager.adjust_underlying_target(_request(climate_entity_id="climate.other", local_temperature=None)) is None
    assert manager.requests[0] is request
    assert len(manager.requests) == 2
