# lasercan_subsystem.py
import commands2
import libgrapplefrc
import constants
import wpilib
from wpilib import SmartDashboard
from libgrapplefrc import LaserCAN

class LaserCANSubsystem(commands2.Subsystem):
    """
    A subsystem for the Grapple Robotics LaserCAN sensor.
    """
    def __init__(self, can_id):
        super().__init__()
        self.lc = LaserCAN(constants.lasercan_id)
        self.lc.setRange(0) #0 = kShort   setRangingMode()
        self.lc.setRegionOfInterest(8,8,16,16)  #setRoi()
        self.last_range = 0.0

    def getLaserCanDistance(self):
        """returns the distance from the laserCAN in millimeters"""
        measurement = self.lc.get_measurement() #getMeasurement()
        #meas_sigma = self.lc.getRangeSigma()
        #print(f"lc measurement is {measurement}")
        if (measurement != None and self.lc.getStatus() == 0): #0 = kValid
            return measurement #distance in mm
        else:
            return 1000
        
    def get_distance_mm(self) -> float:
        """
        Get the distance from the LaserCAN sensor in millimeters.
        """
        # Use getRange() to get the distance.
        range_mm = self.lc.get_measurement()  #getMeasurement()
        #print(f"lc_range is {range_mm}")
        # Check for valid status before returning the value.
        if (range_mm != None and self.lc.getStatus() == 0):
            self.last_range = range_mm
            return self.last_range
        else:
            return 1000

    def periodic(self):
        """
        This method is called periodically by the CommandScheduler.
        """
        # We can add a periodic printout to see the distance in real-time.
        distance = self.get_distance_mm()
        wpilib.SmartDashboard.putNumber("Get Distance (mm)", distance)
        wpilib.SmartDashboard.putNumber("LaserCAN Distance (mm)", self.getLaserCanDistance())
        print(self.lc.get_measurement.__doc__)


