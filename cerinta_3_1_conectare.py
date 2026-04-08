
"""
Cerința 3.1 - Conectarea la CoppeliaSim și inspecția scenei.
"""
import time
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

def main():
    # Conectare
    client = RemoteAPIClient()
    sim = client.require('sim')

    print("=" * 50)
    print("CONEXIUNE STABILITĂ")
    print("=" * 50)

    # Versiunea simulatorului
    version = sim.getInt32Param(sim.intparam_program_version)
    print(f"Versiune CoppeliaSim: {version}")

    # Obține handle-urile
    robot = sim.getObject('/PioneerP3DX')
    left_motor = sim.getObject('/PioneerP3DX/leftMotor')
    right_motor = sim.getObject('/PioneerP3DX/rightMotor')

    sensors = []
    for i in range(16):
        sensor = sim.getObject(f'/PioneerP3DX/ultrasonicSensor[{i}]')
        sensors.append(sensor)

    print(f"\nHandle-uri obținute:")
    print(f"  Robot: {robot}")
    print(f"  Motor stâng: {left_motor}")
    print(f"  Motor drept: {right_motor}")
    print(f"  Senzori: {[s for s in sensors]}")

    # Pornește simularea pentru a citi date
    sim.startSimulation()
    time.sleep(0.5)

    try:
        # Poziția robotului
        pos = sim.getObjectPosition(robot, sim.handle_world)
        print(f"\nPoziția robotului:")
        print(f"  X = {pos[0]:.3f} m")
        print(f"  Y = {pos[1]:.3f} m")
        print(f"  Z = {pos[2]:.3f} m")

        # Citire senzori
        print(f"\nCitire inițială senzori:")
        print("-" * 50)
        for i, sensor in enumerate(sensors):
            result, distance, *rest = sim.readProximitySensor(sensor)
            if result:
                print(f"  Sensor[{i:2d}]: DETECTAT la {distance:.3f} m")
            else:
                print(f"  Sensor[{i:2d}]: NIMIC detectat")

    finally:
        sim.stopSimulation()
        print("\nSimulare oprită.")

if __name__ == '__main__':
    main()