import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import math
import time
from dijkstra import Dijkstra
from astar_algorithm import AStarPlanner


def create_obstacles():
    """Membuat obstacle map"""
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
    for i in range(0, 21):
        ox.append(i)
        oy.append(30.0)
    for i in range(-10, 11):
        ox.append(i)
        oy.append(10.0)
    return ox, oy


def main():
    print("Generating comparison image...")
    
    sx, sy = -5.0, -5.0
    gx, gy = 50.0, 50.0
    grid_size, robot_radius = 2.0, 1.0
    ox, oy = create_obstacles()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
    
    # Dijkstra
    ax1.plot(ox, oy, ".k")
    ax1.plot(sx, sy, "og", markersize=10, label="Start")
    ax1.plot(gx, gy, "xb", markersize=15, label="Goal")
    ax1.grid(True)
    ax1.axis("equal")
    ax1.set_title("Dijkstra's Algorithm", fontsize=14, fontweight='bold')
    ax1.legend()
    
    # A*
    ax2.plot(ox, oy, ".k")
    ax2.plot(sx, sy, "og", markersize=10, label="Start")
    ax2.plot(gx, gy, "xb", markersize=15, label="Goal")
    ax2.grid(True)
    ax2.axis("equal")
    ax2.set_title("A* Algorithm", fontsize=14, fontweight='bold')
    ax2.legend()
    
    plt.tight_layout()
    plt.savefig('results/comparison.png', dpi=150, bbox_inches='tight')
    print("Image saved to: results/comparison.png")


if __name__ == '__main__':
    main()
