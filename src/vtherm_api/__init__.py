"""Public package for the Versatile Thermostat API."""

from .command_receipt import (
    AppliedCommandReceipt,
    CommandAlteration,
    CommandReceiptCallback,
    CommandReceiptKind,
    InterfaceCommandReceiptScheduler,
)
from .interfaces import (
    InterfaceCycleScheduler,
    InterfaceFeatureManager,
    InterfaceFeatureManagerFactory,
    InterfacePropAlgorithmFactory,
    InterfacePropAlgorithmHandler,
    InterfaceThermostat,
    InterfaceThermostatRuntime,
    InterfaceTemperatureTimestampRuntime,
    UnderlyingDiagnosticState,
    ValveDiagnosticState,
)
from .calibration_modifier import CalibrationOffsetRequest, InterfaceCalibrationOffsetModifier
from .const import UNDERLYING_HOOK_TIMEOUT_SEC
from .external_command import (
    ExternalCommandInfo,
    ExternalCommandKind,
    ExternalCommandSource,
    InterfaceExternalCommandHook,
)
from .external_demand import (
    ExternalDemand,
    ExternalDemandResult,
    ExternalDemandStatus,
    InterfaceExternalDemandRuntime,
    InterfaceUnderlyingCommandSentHook,
    UnderlyingCommandKind,
    UnderlyingCommandOutcome,
    UnderlyingCommandReport,
)
from .inhibition import InhibitionNotStartedError
from .log_collector import (
    VThermLogEntry,
    VThermLogHandler,
    VThermLogger,
    async_export_logs,
    get_vtherm_logger,
    write_event_log,
)
from .plugin_climate import PluginClimate
from .setpoint_modifier import InterfaceSetpointModifier
from .timed_preset import InterfacePresetExpirationHold
from .underlying_hooks import (
    InterfaceUnderlyingHvacModeHook,
    InterfaceUnderlyingPowerHook,
    InterfaceValveCommandHook,
    PowerCommandKind,
    UnderlyingPowerCommand,
    ValveCommand,
    ValveCommandCause,
)
from .underlying_observation import (
    InterfaceUnderlyingObservationHook,
    UnderlyingObservation,
    UnderlyingObservationKind,
)
from .ui_plugin import UiPlugin
from .valve_write import InterfaceValveWriteHook, ValveWriteDecision, ValveWriteRequest
from .vtherm_api import VThermAPI

__version__ = "0.14.0"

__all__ = [
    "AppliedCommandReceipt",
    "CalibrationOffsetRequest",
    "CommandAlteration",
    "CommandReceiptCallback",
    "CommandReceiptKind",
    "ExternalCommandInfo",
    "ExternalCommandKind",
    "ExternalCommandSource",
    "ExternalDemand",
    "ExternalDemandResult",
    "ExternalDemandStatus",
    "InhibitionNotStartedError",
    "InterfaceCalibrationOffsetModifier",
    "InterfaceCommandReceiptScheduler",
    "InterfaceCycleScheduler",
    "InterfaceExternalCommandHook",
    "InterfaceExternalDemandRuntime",
    "InterfaceFeatureManager",
    "InterfaceFeatureManagerFactory",
    "InterfacePresetExpirationHold",
    "InterfacePropAlgorithmFactory",
    "InterfacePropAlgorithmHandler",
    "InterfaceSetpointModifier",
    "InterfaceThermostat",
    "InterfaceThermostatRuntime",
    "InterfaceTemperatureTimestampRuntime",
    "InterfaceUnderlyingCommandSentHook",
    "InterfaceUnderlyingHvacModeHook",
    "InterfaceUnderlyingObservationHook",
    "InterfaceUnderlyingPowerHook",
    "InterfaceValveCommandHook",
    "InterfaceValveWriteHook",
    "PowerCommandKind",
    "UNDERLYING_HOOK_TIMEOUT_SEC",
    "UnderlyingCommandKind",
    "UnderlyingCommandOutcome",
    "UnderlyingCommandReport",
    "UnderlyingDiagnosticState",
    "UnderlyingObservation",
    "UnderlyingObservationKind",
    "UnderlyingPowerCommand",
    "ValveCommand",
    "ValveCommandCause",
    "ValveDiagnosticState",
    "ValveWriteDecision",
    "ValveWriteRequest",
    "PluginClimate",
    "UiPlugin",
    "VThermAPI",
    "VThermLogEntry",
    "VThermLogHandler",
    "VThermLogger",
    "async_export_logs",
    "get_vtherm_logger",
    "write_event_log",
    "__version__",
]
