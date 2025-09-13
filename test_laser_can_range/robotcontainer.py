import wpilib
import phoenix5
import constants
import commands2
import libgrapplefrc

from commands.canrange_command import CheckCANrangeCommand
from commands.readlc_command import ReadLaserCommand
from subsystems.lasercan_subsystem import LaserCANSubsystem
from subsystems.canrange_subsystem import CanRangeSubsystem

class RobotContainer:
    def __init__(self):
        # Subsystems
        self.canrange_subsystem = CanRangeSubsystem(constants.canrange_id)
        self.lasercan_subsystem = LaserCANSubsystem(constants.lasercan_id)

        # Commands
        # The driver's controller
        self.driver_controller = commands2.button.CommandXboxController(constants.kDriverControllerPort) # or use Joystick if appropriate

        # The game piece controller
        self.game_controller = commands2.button.CommandXboxController(constants.kGameControllerPort)

        # For the laser sensor, we'll run a command to periodically read the distance.
        #self.lasercan_subsystem.setDefaultCommand(readlc_command(self.lasercan_subsystem))


        # You can also create commands that use the CANifier's distance
        # For instance, a command to stop a mechanism if the rangefinder detects something too close
        # Or a command to drive to a certain distance using the rangefinder
        # These commands would require the CANifierSubsystem as a requirement using getRequirements()

        self.configure_button_bindings()
        """
        def get_my_boolean_condition(self):
            # This is where your sensor reading or other boolean input goes
            # For this example, let's simulate a condition that is initially True and then becomes False
            return wpilib.Timer.getFPGATimestamp() < 5.0 # True for the first 5 seconds, then False
        """

    def configure_button_bindings(self):
        # Example: Set LEDs to red when the 'A' button is pressed
        #self.driver_controller.a().whileTrue(commands2.RepeatCommand(SetLedColor(self.led_subsystem, 255, 0, 0)))  # uncomment to control LED
        #self.driver_controller.a().onTrue(SetLedColor(self.led_subsystem, 255, 0, 0))

        """ START CANRange BUTTON CONFIG:"""
        self.driver_controller.a().onTrue(CheckCANrangeCommand(self.canrange_subsystem))
        """ END CANRange BUTTON CONFIG:"""

        """ START LaserCAN BUTTON CONFIG:"""
        self.driver_controller.x().onTrue(ReadLaserCommand(self.lasercan_subsystem))
        """ END LaserCAN BUTTON CONFIG:"""

        print("configure_button_bindings complete")

    def getAutonomousCommand(self) -> commands2.Command:
        """
        Use this to define the command that runs during autonomous.
        """
        #return commands2.cmd.none()
        print("robotcontainer getAuto")
        pass