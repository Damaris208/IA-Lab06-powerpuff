"""
Generarea celor 3 grafice pentru Tema B din fisierul CSV folosind Matplotlib.
"""
import csv
import matplotlib.pyplot as plt

def main():
    timestamps = []
    v_left = []
    v_right = []
    # O lista pentru a pastra lista activarilor senzorilor 0-7 in timp
    s_heatmap = [[] for _ in range(8)]
    pos_x = []
    pos_y = []
    
    with open('tema_b_log_braitenberg.csv', 'r') as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            timestamps.append(float(row[0]))
            v_left.append(float(row[1]))
            v_right.append(float(row[2]))
            
            for i in range(8):
                dist = float(row[3+i])
                # Convertim in grad de apropiere: 1 = f. aproape, 0 = nu a detectat nimic
                activare = max(0.0, 1.0 - dist/1.0)
                s_heatmap[i].append(activare)
                
            pos_x.append(float(row[11]))
            pos_y.append(float(row[12]))

    # 1. Traiectoria robotului în planul XY
    plt.figure(figsize=(8, 6))
    plt.plot(pos_x, pos_y, label='Traiectorie parcursa', color='blue')
    plt.plot(pos_x[0], pos_y[0], 'go', label='Start') # marker verde Start
    plt.plot(pos_x[-1], pos_y[-1], 'ro', label='Stop') # marker rosu Stop
    plt.title('Traiectoria robotului in planul XY')
    plt.xlabel('Pozitia X (m)')
    plt.ylabel('Pozitia Y (m)')
    plt.grid(True)
    plt.legend()
    plt.savefig('traiectorie.png')
    plt.close()

    # 2. Vitezele v_left și v_right în funcție de timp
    plt.figure(figsize=(10, 5))
    plt.plot(timestamps, v_left, label='Viteza motor stang', color='red')
    plt.plot(timestamps, v_right, label='Viteza motor drept', color='blue')
    plt.title('Vitezele motoarelor stanga/dreapta in timp')
    plt.xlabel('Timp (secunde)')
    plt.ylabel('Viteza (rad/s)')
    plt.grid(True)
    plt.legend()
    plt.savefig('viteze.png')
    plt.close()

    # 3. Heatmap-ul activării senzorilor în timp
    plt.figure(figsize=(12, 6))
    plt.imshow(s_heatmap, aspect='auto', cmap='hot', interpolation='nearest',
               extent=[timestamps[0], timestamps[-1], 7.5, -0.5])
    plt.colorbar(label='Activare (1=Obstacol Critic, 0=Liber)')
    plt.title('Heatmap-ul activarii senzorilor in timp')
    plt.xlabel('Timp (secunde)')
    plt.ylabel('Index Senzor Ultrasonic')
    plt.yticks(range(8), ['s0', 's1', 's2', 's3', 's4', 's5', 's6', 's7'])
    plt.savefig('heatmap_senzori.png')
    plt.close()

    print("Imaginile au fost generate: traiectorie.png, viteze.png, heatmap_senzori.png")

if __name__ == '__main__':
    main()