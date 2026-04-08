"""
Tema B - Braitenberg cu înregistrare de date
"""
import time
import csv
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

V_BASE = 3.0 
V_MAX = 6.0 
K_SENSOR = 6.0 
SENSOR_MAX = 1.0 

# Ponderile pentru evitarea obstacolelor (Frică)
WEIGHTS = [
    (+0.5, -0.5), # S0
    (+1.0, -1.0), # S1
    (+1.5, -1.5), # S2
    (+2.0, -2.0), # S3
    (-2.0, +2.0), # S4
    (-1.5, +1.5), # S5
    (-1.0, +1.0), # S6
    (-0.5, +0.5), # S7
]

def main():
    client = RemoteAPIClient()
    sim = client.require('sim')
    
    robot = sim.getObject('/PioneerP3DX')
    left_motor = sim.getObject('/PioneerP3DX/leftMotor')
    right_motor = sim.getObject('/PioneerP3DX/rightMotor')
    sensors = [sim.getObject(f'/PioneerP3DX/ultrasonicSensor[{i}]') for i in range(16)]
    
    # Deschidem CSV-ul
    csv_file = open('tema_b_log_braitenberg.csv', mode='w', newline='')
    writer = csv.writer(csv_file)
    # Cap de tabel cu coloanele cerute
    writer.writerow(['timestamp', 'v_left', 'v_right', 's0', 's1', 's2', 's3', 's4', 's5', 's6', 's7', 'pos_x', 'pos_y'])
    
    sim.startSimulation()
    print("Vehicul Braitenberg (logging) pornit. Apasa Ctrl+C pentru a te opri si a genera CSV-ul.")
    
    start_time = time.time()
    
    try:
        while True:
            current_time = time.time() - start_time
            
            v_left = V_BASE
            v_right = V_BASE
            s_distances = []
            
            # Calcule viteze si colectare date senzori (doar indicii 0-7)
            for i, (w_l, w_r) in enumerate(WEIGHTS):
                result, distance, *_ = sim.readProximitySensor(sensors[i])
                dist_val = distance if result else SENSOR_MAX
                s_distances.append(dist_val)
                
                if result:
                    proximity = max(0.0, min(1.0, 1.0 - (distance / SENSOR_MAX)))
                    v_left += K_SENSOR * w_l * proximity
                    v_right += K_SENSOR * w_r * proximity
            
            v_left = max(-V_MAX, min(V_MAX, v_left))
            v_right = max(-V_MAX, min(V_MAX, v_right))
            
            # Actionare motoare
            sim.setJointTargetVelocity(left_motor, v_left)
            sim.setJointTargetVelocity(right_motor, v_right)
            
            # Preluare pozitie
            pos = sim.getObjectPosition(robot, sim.handle_world)
            
            # Scriere linie noua in fisierul CSV
            row = [current_time, v_left, v_right] + s_distances + [pos[0], pos[1]]
            writer.writerow(row)
            
            time.sleep(0.05) # bucla la ~20 Hz
            
    except KeyboardInterrupt:
        print("\nSimulare oprita de utilizator.")
    finally:
        sim.setJointTargetVelocity(left_motor, 0.0)
        sim.setJointTargetVelocity(right_motor, 0.0)
        sim.stopSimulation()
        csv_file.close()

if __name__ == '__main__':
    main()