import os
import runpy
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ['PF_CAPTURE_MAP']='/Game/PowerFacility/Maps/L_RobotShowcase'
os.environ['PF_CAPTURE_SUBDIR']='RobotsFinal'
os.environ['PF_CAPTURE_CAMERAS']='CAM_Robot_Lineup,CAM_Robot_Breacher,CAM_Robot_Sentry,CAM_Robot_Warden'
runpy.run_path(os.path.join(ROOT,'Scripts','capture_power_facility.py'),run_name='__main__')
