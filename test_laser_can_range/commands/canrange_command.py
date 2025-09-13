import commands2
from subsystems.canrange_subsystem import CanRangeSubsystem

class CheckCANrangeCommand(commands2.Command):
    """
    A command that checks the CANrange and prints status.
    """
    def __init__(self, canrange_subsystem: CanRangeSubsystem) -> None:
        super().__init__()
        self.canrange_subsystem = canrange_subsystem
        self.addRequirements(canrange_subsystem)

    def initialize(self) -> None:
        print("Starting CheckCANrangeCommand...")

    def execute(self) -> None:
        if self.canrange_subsystem.is_target_detected():
            distance = self.canrange_subsystem.get_distance()
            print(f"Object detected at: {distance:.2f} meters")
        else:
            print("No object detected.")

    def isFinished(self) -> bool:
        # This command runs only once.
        return True

    def end(self, interrupted: bool) -> None:
        if interrupted:
            print("CheckCANrangeCommand was interrupted.")
        else:
            print("CheckCANrangeCommand finished.")