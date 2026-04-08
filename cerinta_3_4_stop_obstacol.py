"""
Cerința 3.4 - Oprire automată la obstacol.
"""
import time
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

V_FORWARD = 2.0  # rad/s
STOP_DISTANCE = 0.5  # metri
FRONT_SENSORS = [2, 3, 4, 5]  # indecși senzori frontali


def get_min_front_distance(sim, sensors):
    """Returnează distanța minimă detectată de senzorii frontali."""
    min_dist = 1.0  # raza maximă

    for idx in FRONT_SENSORS:
        result, distance, *_ = sim.readProximitySensor(sensors[idx])
        if result and distance < min_dist:
            min_dist = distance

    return min_dist


def main():
    client = RemoteAPIClient()
    sim = client.require('sim')

    left_motor = sim.getObject('/PioneerP3DX/leftMotor')
    right_motor = sim.getObject('/PioneerP3DX/rightMotor')

    # Obține senzorii
    sensors = []
    for i in range(16):
        sensor = sim.getObject(f'/PioneerP3DX/ultrasonicSensor[{i}]')
        sensors.append(sensor)

    sim.startSimulation()
    print(f"Robot pornește. Se oprește la obstacol < {STOP_DISTANCE} m.")
    print("Apasă Ctrl+C pentru oprire.\n")

    try:
        while True:
            dist_front = get_min_front_distance(sim, sensors)

            if dist_front < STOP_DISTANCE:
                # Obstacol detectat - oprire
                sim.setJointTargetVelocity(left_motor, 0)
                sim.setJointTargetVelocity(right_motor, 0)
                print(f"[OPRIT] Obstacol la {dist_front:.3f} m", end="\r")
            else:
                # Drum liber - merge înainte
                sim.setJointTargetVelocity(left_motor, V_FORWARD)
                sim.setJointTargetVelocity(right_motor, V_FORWARD)
                print(f"[MERS] Distanță frontală: {dist_front:.3f} m    ", end="\r")

            time.sleep(0.05)  # 20 Hz

    except KeyboardInterrupt:
        print("\n\nOprire manuală.")
    finally:
        sim.setJointTargetVelocity(left_motor, 0)
        sim.setJointTargetVelocity(right_motor, 0)
        sim.stopSimulation()
        print("Simulare oprită.")


if __name__ == '__main__':
    main()