import matplotlib.pyplot as plt
import math
import time
from dijkstra import Dijkstra
from astar_algorithm import AStarPlanner


def create_obstacles():
    """
    Membuat obstacle map yang sama untuk kedua algoritma
    """
    ox, oy = [], []

    # Boundary
    for i in range(-10, 60):
        ox.append(i)
        oy.append(-10.0)

    for i in range(-10, 60):
        ox.append(60.0)
        oy.append(i)

    for i in range(-10, 61):
        ox.append(i)
        oy.append(60.0)

    for i in range(-10, 61):
        ox.append(-10.0)
        oy.append(i)

    # Internal obstacles
    for i in range(-10, 40):
        ox.append(20.0)
        oy.append(i)

    for i in range(0, 40):
        ox.append(40.0)
        oy.append(60.0 - i)
        
    # Obstacle tambahan
    for i in range(0, 21):
        ox.append(i)
        oy.append(30.0)
    
    for i in range(-10, 11):
        ox.append(i)
        oy.append(10.0)

    return ox, oy


def main():
    print("=" * 50)
    print("Perbandingan Algoritma Dijkstra vs A*")
    print("=" * 50)

    # Parameter
    sx = -5.0
    sy = -5.0
    gx = 50.0
    gy = 50.0
    grid_size = 2.0
    robot_radius = 1.0

    # Buat obstacle map
    ox, oy = create_obstacles()

    # Setup figure dengan 2 subplot
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

    # ============ DIJKSTRA ============
    print("\n[1] Menjalankan Dijkstra's Algorithm...")
    ax1.plot(ox, oy, ".k")
    ax1.plot(sx, sy, "og", markersize=10, label="Start")
    ax1.plot(gx, gy, "xb", markersize=15, label="Goal")
    ax1.grid(True)
    ax1.axis("equal")
    ax1.set_title("Dijkstra's Algorithm", fontsize=14, fontweight='bold')
    ax1.legend()

    plt.sca(ax1)
    
    start_time = time.time()
    dijkstra = Dijkstra(ox, oy, grid_size, robot_radius)
    rx_dijkstra, ry_dijkstra = dijkstra.planning(sx, sy, gx, gy)
    dijkstra_time = time.time() - start_time

    if rx_dijkstra:
        ax1.plot(rx_dijkstra, ry_dijkstra, "-r", linewidth=2, label="Path")
        path_length_dijkstra = sum([math.hypot(rx_dijkstra[i+1] - rx_dijkstra[i], 
                                               ry_dijkstra[i+1] - ry_dijkstra[i]) 
                                    for i in range(len(rx_dijkstra)-1)])
        print(f"   ✓ Path ditemukan!")
        print(f"   - Waktu komputasi: {dijkstra_time:.4f} detik")
        print(f"   - Panjang path: {path_length_dijkstra:.2f} m")
    else:
        print("   ✗ Path tidak ditemukan")
        path_length_dijkstra = 0

    # ============ A* ============
    print("\n[2] Menjalankan A* Algorithm...")
    ax2.plot(ox, oy, ".k")
    ax2.plot(sx, sy, "og", markersize=10, label="Start")
    ax2.plot(gx, gy, "xb", markersize=15, label="Goal")
    ax2.grid(True)
    ax2.axis("equal")
    ax2.set_title("A* Algorithm", fontsize=14, fontweight='bold')
    ax2.legend()

    plt.sca(ax2)
    
    start_time = time.time()
    astar = AStarPlanner(ox, oy, grid_size, robot_radius)
    rx_astar, ry_astar = astar.planning(sx, sy, gx, gy)
    astar_time = time.time() - start_time

    if rx_astar:
        ax2.plot(rx_astar, ry_astar, "-r", linewidth=2, label="Path")
        path_length_astar = sum([math.hypot(rx_astar[i+1] - rx_astar[i], 
                                            ry_astar[i+1] - ry_astar[i]) 
                                for i in range(len(rx_astar)-1)])
        print(f"   ✓ Path ditemukan!")
        print(f"   - Waktu komputasi: {astar_time:.4f} detik")
        print(f"   - Panjang path: {path_length_astar:.2f} m")
    else:
        print("   ✗ Path tidak ditemukan")
        path_length_astar = 0

    # ============ PERBANDINGAN ============
    print("\n" + "=" * 50)
    print("HASIL PERBANDINGAN")
    print("=" * 50)
    print(f"Dijkstra - Waktu: {dijkstra_time:.4f}s | Panjang: {path_length_dijkstra:.2f}m")
    print(f"A*       - Waktu: {astar_time:.4f}s | Panjang: {path_length_astar:.2f}m")
    print("-" * 50)
    
    if astar_time > 0:
        speedup = dijkstra_time / astar_time
        print(f"A* lebih cepat {speedup:.2f}x dari Dijkstra")
    
    print("=" * 50)

    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    main()
