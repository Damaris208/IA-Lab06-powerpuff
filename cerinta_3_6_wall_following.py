"""
Cerința 3.6 - Wall-following: urmărirea peretelui din dreapta.
"""
import time
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

V_BASE = 2.0  # rad/s
TARGET_DIST = 0.4  # metri - distanța țintă față de perete
K_P = 3.0  # coeficient proporțional
FRONT_STOP = 0.4  # metri - distanță declanșare viraj frontal
SENSOR_MAX = 1.0

RIGHT_SENSORS = [8, 9]  # senzori laterali dreapta
FRONT_SENSORS = [3, 4]  # senzori frontali


def get_min_distance(sim, sensors, indices):
    """Returnează distanța minimă pentru un grup de senzori."""
    min_dist = SENSOR_MAX

    for idx in indices:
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
    print(f"Wall-following pornit. Distanță țintă: {TARGET_DIST} m față de peretele drept.")
    print("Apasă Ctrl+C pentru oprire.\n")

    try:
        while True:
            dist_right = get_min_distance(sim, sensors, RIGHT_SENSORS)
            dist_front = get_min_distance(sim, sensors, FRONT_SENSORS)

            if dist_front < FRONT_STOP:
                # Obstacol frontal - viraj stânga
                v_left = -V_BASE
                v_right = V_BASE
                state = f"VIREAZĂ STÂNGA (frontal={dist_front:.2f}m)"

            elif dist_right >= SENSOR_MAX * 0.95:
                # Nu există perete - caută perete (viraj dreapta)
                v_left = V_BASE
                v_right = V_BASE * 0.5
                state = "CAUTĂ PERETE (viraj dreapta)"

            else:
                # Controller proporțional pentru urmărire perete
                error = dist_right - TARGET_DIST
                v_left = V_BASE + K_P * error
                v_right = V_BASE - K_P * error

                # Limitează vitezele
                cap = V_BASE * 1.5
                v_left = max(-cap, min(cap, v_left))
                v_right = max(-cap, min(cap, v_right))

                state = f"URMĂREȘTE (d={dist_right:.2f}m, err={error:+.2f}m)"

            sim.setJointTargetVelocity(left_motor, v_left)
            sim.setJointTargetVelocity(right_motor, v_right)

            print(f"{state:<50} vS={v_left:+5.2f} vD={v_right:+5.2f}", end="\r")
            time.sleep(0.05)

    except KeyboardInterrupt:
        print("\n\nWall-follower oprit.")
    finally:
        sim.setJointTargetVelocity(left_motor, 0)
        sim.setJointTargetVelocity(right_motor, 0)
        sim.stopSimulation()


if __name__ == '__main__':
    main()