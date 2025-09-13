# canifier_subsystem.py
import commands2
import constants
import wpilib
import phoenix5
from phoenix6.hardware import CANrange
from wpilib import SmartDashboard

class CanRangeSubsystem(commands2.Subsystem):
    def __init__(self, can_id):
        super().__init__()
        # Assuming device ID 0 on the default roboRIO CAN bus
        self.can_range = CANrange(constants.canrange_id)
        self.distance_signal = self.can_range.get_distance()
        self.is_detected_signal = self.can_range.get_is_detected()
        # You might want to initialize any specific CANrange settings here

        #https://api.ctr-electronics.com/phoenix6/release/python/autoapi/phoenix6/configs/canrange_configs/index.html

    def get_distance(self) -> float:
        """
        Gets the measured distance from the CANrange sensor.
        Returns the distance in meters.
        """
        return self.distance_signal.value_as_double

    def is_target_detected(self) -> bool:
        """
        Checks if an object is detected within the configured proximity threshold.
        """
        return self.is_detected_signal.refresh()

    def periodic(self) -> None:
        """
        Optional: Publish data to the SmartDashboard for monitoring.
        """
        SmartDashboard.putNumber("CANrange Distance (m)", self.get_distance())
        #SmartDashboard.putBoolean("CANrange Detected", self.is_target_detected())
        distance_signal = self.can_range.get_distance()