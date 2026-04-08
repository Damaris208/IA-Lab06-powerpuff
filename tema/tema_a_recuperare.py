"""
Tema A - Evitare cu recuperare (mașină de stări)
Robotul evită obstacolele folosind 3 stări: FORWARD, BACKWARD, TURNING.
"""

import time
import random
from enum import Enum
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

# ============ PARAMETRI ============
V_FORWARD = 2.0
V_BACKWARD = -1.5
V_TURN = 0.7

STOP_DISTANCE = 0.5
BACKUP_TIME = 0.5
TURN_TIME = 0.5

FRONT_SENSORS = [2, 3, 4, 5]
SENSOR_MAX = 1.0


# ============ STĂRI ============
class RobotState(Enum):
    FORWARD = 1
    BACKWARD = 2
    TURNING = 3


# ============ FUNCȚII ============
def set_velocity(sim, left, right, vl, vr):
    sim.setJointTargetVelocity(left, vl)
    sim.setJointTargetVelocity(right, vr)


def get_min_front_distance(sim, sensors):
    min_dist = SENSOR_MAX
    for idx in FRONT_SENSORS:
        result, distance, *_ = sim.readProximitySensor(sensors[idx])
        if result and distance < min_dist:
            min_dist = distance
    return min_dist


def next_state(current_state, dist_front, state_timer):
    """
    Decide următoarea stare în funcție de:
    - starea curentă
    - distanța față de obstacol
    - timpul petrecut în stare
    """

    if current_state == RobotState.FORWARD:
        if dist_front < STOP_DISTANCE:
            return RobotState.BACKWARD

    elif current_state == RobotState.BACKWARD:
        if state_timer >= BACKUP_TIME:
            return RobotState.TURNING

    elif current_state == RobotState.TURNING:
        if state_timer >= TURN_TIME:
            return RobotState.FORWARD

    return current_state


# ============ MAIN ============
def main():
    client = RemoteAPIClient()
    sim = client.require('sim')

    left_motor = sim.getObject('/PioneerP3DX/leftMotor')
    right_motor = sim.getObject('/PioneerP3DX/rightMotor')

    sensors = [sim.getObject(f'/PioneerP3DX/ultrasonicSensor[{i}]') for i in range(16)]

    sim.startSimulation()
    print("Simulare pornită - Tema A")

    current_state = RobotState.FORWARD
    state_timer = 0.0
    turn_direction = 1

    try:
        while True:
            dist_front = get_min_front_distance(sim, sensors)

            # --- TRANZIȚIE STARE ---
            new_state = next_state(current_state, dist_front, state_timer)

            if new_state != current_state:
                print(f"\n{current_state.name} -> {new_state.name}")
                current_state = new_state
                state_timer = 0.0

                if current_state == RobotState.BACKWARD:
                    turn_direction = random.choice([-1, 1])
                    print(f"Direcție aleasă: {'STÂNGA' if turn_direction == 1 else 'DREAPTA'}")

            # --- ACȚIUNI ---
            if current_state == RobotState.FORWARD:
                set_velocity(sim, left_motor, right_motor, V_FORWARD, V_FORWARD)
                print(f"[FORWARD] dist={dist_front:.2f}", end="\r")

            elif current_state == RobotState.BACKWARD:
                set_velocity(sim, left_motor, right_motor, V_BACKWARD, V_BACKWARD)
                print(f"[BACKWARD] t={state_timer:.2f}", end="\r")

            elif current_state == RobotState.TURNING:
                if turn_direction == 1:
                    set_velocity(sim, left_motor, right_motor, -V_TURN, V_TURN)
                else:
                    set_velocity(sim, left_motor, right_motor, V_TURN, -V_TURN)
                print(f"[TURNING] t={state_timer:.2f}", end="\r")

            # timp
            time.sleep(0.05)
            state_timer += 0.05

    except KeyboardInterrupt:
        print("\nStop manual")

    finally:
        set_velocity(sim, left_motor, right_motor, 0, 0)
        sim.stopSimulation()
        print("Simulare oprită")


if __name__ == '__main__':
    main()