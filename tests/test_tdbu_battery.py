"""Tests for the battery parsing of Top Down Bottom Up blinds."""

from motionblinds.motion_blinds import DEVICE_TYPE_TDBU, MotionTopDownBottomUp


def _tdbu_report(battery_t, battery_b):
    return {
        "msgType": "Report",
        "mac": "abcdefghijkl0001",
        "deviceType": DEVICE_TYPE_TDBU,
        "data": {
            "type": 9,
            "operation_T": 1,
            "operation_B": 1,
            "currentPosition_T": 0,
            "currentPosition_B": 100,
            "currentState_T": 3,
            "currentState_B": 3,
            "voltageMode": 1,
            "batteryLevel_T": battery_t,
            "batteryLevel_B": battery_b,
            "wirelessMode": 1,
            "RSSI_T": -50,
            "RSSI_B": -50,
        },
    }


def test_battery_voltage_above_ac_threshold_does_not_raise():
    """A battery report of 100 V or more has no battery level and must not raise."""
    blind = MotionTopDownBottomUp(
        gateway=None, mac="abcdefghijkl0001", device_type=DEVICE_TYPE_TDBU
    )

    blind._parse_response(_tdbu_report(battery_t=1200, battery_b=38419))

    assert blind._battery_voltage == {"T": 12.0, "B": 384.19}
    assert blind._battery_level["B"] is None
    assert blind._battery_level["T"] is not None


def test_normal_battery_report_is_parsed():
    """A regular report still gives a battery level for both motors."""
    blind = MotionTopDownBottomUp(
        gateway=None, mac="abcdefghijkl0001", device_type=DEVICE_TYPE_TDBU
    )

    blind._parse_response(_tdbu_report(battery_t=1200, battery_b=1100))

    assert blind._battery_voltage == {"T": 12.0, "B": 11.0}
    assert blind._battery_level["T"] is not None
    assert blind._battery_level["B"] is not None
