import commands2
import wpilib
from subsystems import lasercan_subsystem
from subsystems.lasercan_subsystem import LaserCANSubsystem

class ReadLaserCommand(commands2.RunCommand):
    """
    A command to continuously read the distance from the laser sensor.
    """
    def __init__(self, subsystem: LaserCANSubsystem):
        # The command requires the LaserSensorSubsystem to ensure no other
        # commands are using it at the same time.
        super().__init__(lambda: self._read_and_display(), subsystem)
        self.subsystem = subsystem

    def _read_and_display(self):
        # This method is called repeatedly while the command is running.
        # The subsystem's periodic method already handles displaying the data.
        pass