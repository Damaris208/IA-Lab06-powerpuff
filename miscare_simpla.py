"""
Mișcare simplă - robotul merge înainte 3 secunde
"""
import time
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

# Conectare
client = RemoteAPIClient()
sim = client.require('sim')

# Obține handle-urile motoarelor
left_motor = sim.getObject('/PioneerP3DX/leftMotor')
right_motor = sim.getObject('/PioneerP3DX/rightMotor')

# Pornește simularea
sim.startSimulation()
print("Simulare pornită")

try:
    print("Robotul merge înainte...")
    # Setează viteza ambelor motoare la 2 rad/s (mers înainte)
    sim.setJointTargetVelocity(left_motor, 2.0)
    sim.setJointTargetVelocity(right_motor, 2.0)

    # Așteaptă 3 secunde
    time.sleep(3)

    print("Robotul se oprește")
    # Oprește motoarele
    sim.setJointTargetVelocity(left_motor, 0.0)
    sim.setJointTargetVelocity(right_motor, 0.0)

    time.sleep(1)

finally:
    # Oprește simularea
    sim.stopSimulation()
    print("Simulare oprită")