"""
Cerința 3.5 - Vehicul Braitenberg: evitare obstacole (tip "Frică").
"""
import time
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

V_BASE = 3.0  # rad/s - viteza de bază
V_MAX = 6.0  # rad/s - viteză maximă
K_SENSOR = 6.0  # factor de amplificare
SENSOR_MAX = 1.0  # raza maximă senzor

# Ponderi pentru senzorii 0-7 (fața robotului)
# (w_motor_stâng, w_motor_drept)
# Conexiuni ipsilaterale = evitare
WEIGHTS = [
    (+0.5, -0.5),  # 0: față-stânga-ext
    (+1.0, -1.0),  # 1: față-stânga
    (+1.5, -1.5),  # 2: față-centru-st
    (+2.0, -2.0),  # 3: față-centru-st
    (-2.0, +2.0),  # 4: față-centru-dr
    (-1.5, +1.5),  # 5: față-centru-dr
    (-1.0, +1.0),  # 6: față-dreapta
    (-0.5, +0.5),  # 7: față-dreapta-ext
]


def compute_braitenberg_velocities(sim, sensors):
    """Calculează vitezele folosind modelul Braitenberg."""
    v_left = V_BASE
    v_right = V_BASE

    for i, (w_left, w_right) in enumerate(WEIGHTS):
        result, distance, *_ = sim.readProximitySensor(sensors[i])

        if result:
            # Normalizează proximitatea (0 = departe, 1 = foarte aproape)
            proximity = 1.0 - (distance / SENSOR_MAX)
            proximity = max(0.0, min(1.0, proximity))

            v_left += K_SENSOR * w_left * proximity
            v_right += K_SENSOR * w_right * proximity

    # Limitează vitezele
    v_left = max(-V_MAX, min(V_MAX, v_left))
    v_right = max(-V_MAX, min(V_MAX, v_right))

    return v_left, v_right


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
    print("Vehicul Braitenberg (evitare) pornit.")
    print("Robotul va naviga autonom printre obstacole.")
    print("Apasă Ctrl+C pentru oprire.\n")

    try:
        iteration = 0
        while True:
            v_left, v_right = compute_braitenberg_velocities(sim, sensors)

            sim.setJointTargetVelocity(left_motor, v_left)
            sim.setJointTargetVelocity(right_motor, v_right)

            # Afișează la fiecare 20 de iterații
            if iteration % 20 == 0:
                print(f"v_stâng = {v_left:+5.2f} rad/s | v_drept = {v_right:+5.2f} rad/s")

            iteration += 1
            time.sleep(0.05)  # 20 Hz

    except KeyboardInterrupt:
        print("\n\nVehicul oprit.")
    finally:
        sim.setJointTargetVelocity(left_motor, 0)
        sim.setJointTargetVelocity(right_motor, 0)
        sim.stopSimulation()


if __name__ == '__main__':
    main()