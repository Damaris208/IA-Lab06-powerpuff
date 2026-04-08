"""
Citește toți senzorii robotului
"""
import time
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

client = RemoteAPIClient()
sim = client.require('sim')

# Obține handle-urile celor 16 senzori
sensors = []
for i in range(16):
    sensor = sim.getObject(f'/PioneerP3DX/ultrasonicSensor[{i}]')
    sensors.append(sensor)

sim.startSimulation()
print("Monitorizare senzori (5 secunde)...")

try:
    for _ in range(10):  # 10 citiri la 0.5 secunde
        print("\n--- Citire senzori ---")
        for i, sensor in enumerate(sensors):
            result, distance, *_ = sim.readProximitySensor(sensor)
            if result:
                print(f"Senzor[{i:2d}]: OBSTACOL la {distance:.3f} m")
            else:
                print(f"Senzor[{i:2d}]: ---")

        time.sleep(0.5)

finally:
    sim.stopSimulation()
    print("\nMonitorizare oprită")