# Pathfinding Algorithm Comparison: Dijkstra vs A*

This program compares two popular pathfinding algorithms: **Dijkstra's Algorithm** and **A* (A-Star) Algorithm** in the context of path planning on a grid with obstacles.

**[Versi Bahasa Indonesia](README.md)**

## Visualization Results

![Dijkstra vs A* Comparison](results/comparison.png)

## Objectives

- Compare computational time performance between Dijkstra and A*
- Analyze the length of paths generated
- Visualize the pathfinding process of both algorithms

## Fundamental Differences

### **Dijkstra's Algorithm**

**Concept:**
- A pathfinding algorithm that explores all possible paths from the start point
- Uses **Greedy** principle - selects nodes with the shortest distance from start
- **Blind Search** - does not consider direction towards goal

**How it Works:**
1. Start from the start node with cost 0
2. Explore all neighbors and calculate distance from start
3. Select the unvisited node with the smallest distance
4. Repeat until reaching the goal
5. Explores **all directions** without considering goal position

**Advantages:**
- Always finds the shortest path (optimal)
- Suitable for graphs with multiple goals
- Reliable and predictable

**Disadvantages:**
- Slow because it explores many irrelevant nodes
- Inefficient for large graphs
- Time complexity: O((V + E) log V)

---

### **A* (A-Star) Algorithm**

**Concept:**
- A pathfinding algorithm that is **directed towards the goal**
- Uses a **heuristic function** to estimate distance to goal
- **Informed Search** - intelligent in choosing exploration direction

**How it Works:**
1. Start from the start node
2. For each node, calculate:
   - **g(n)** = actual distance from start to node n
   - **h(n)** = estimated distance from node n to goal (heuristic)
   - **f(n) = g(n) + h(n)** = total cost
3. Explore nodes with the smallest f(n)
4. Prioritize towards goal based on heuristic
5. More **focused** on finding path to goal

**Heuristic Used:**
```python
h(n) = √((x_current - x_goal)² + (y_current - y_goal)²)
```
Euclidean distance - straight-line distance to goal

**Advantages:**
- Much faster than Dijkstra
- Still optimal if heuristic is admissible
- Efficient for large graphs
- Reduces the number of nodes explored

**Disadvantages:**
- Requires a good heuristic function
- More complex to implement
- Performance depends on heuristic quality

---

## Performance Comparison

| Aspect | Dijkstra | A* |
|--------|----------|-----|
| **Speed** | Slow | Fast |
| **Optimality** | Optimal | Optimal (with admissible heuristic) |
| **Node Exploration** | Many | Few (directed) |
| **Time Complexity** | O((V+E) log V) | O(b^d) but more efficient |
| **Space Complexity** | O(V) | O(V) |
| **Heuristic** | Not needed | Required |
| **Use Case** | Multiple goals, small graph | Single goal, large graph |

### Experiment Results:

Based on running the program with the same obstacle map:

```
COMPARISON RESULTS
================================================
Dijkstra - Time: 0.XXXX s | Length: XX.XX m
A*       - Time: 0.XXXX s | Length: XX.XX m
------------------------------------------------
A* is X.XX times faster than Dijkstra
================================================
```

**Conclusion:**
- A* is consistently **faster** due to directed exploration
- Both algorithms produce **paths of the same length** (optimal)
- A* is vastly superior for pathfinding with a single clear goal

---

## How to Run

### Prerequisites:
```bash
pip install matplotlib numpy
```

### Execution:
```bash
python compare_algorithms.py
```

### Output:
- Side-by-side visualization of both algorithms
- Statistics on computation time and path length
- Performance comparison in terminal

---

## File Structure

```
pathfinding-algorithms/
│
├── dijkstra.py            # Dijkstra's Algorithm Implementation
├── astar_algorithm.py     # A* Algorithm Implementation
├── compare_algorithms.py  # Comparison Program
├── README.md             # Documentation (Indonesian)
├── README_EN.md          # Documentation (English)
└── results/              # Visualization Results Folder
    └── comparison.png
```

---

## Technical Implementation

### Dijkstra's Algorithm
```python
# Priority queue based on cost from start
pq = [(0, start_node)]

while pq:
    current_cost, current_node = heappop(pq)
    
    if current_node == goal:
        return reconstruct_path()
    
    for neighbor in get_neighbors(current_node):
        new_cost = current_cost + cost(current_node, neighbor)
        if new_cost < cost[neighbor]:
            cost[neighbor] = new_cost
            heappush(pq, (new_cost, neighbor))
```

### A* Algorithm
```python
# Priority queue based on f(n) = g(n) + h(n)
pq = [(0 + heuristic(start, goal), 0, start_node)]

while pq:
    f, g, current_node = heappop(pq)
    
    if current_node == goal:
        return reconstruct_path()
    
    for neighbor in get_neighbors(current_node):
        new_g = g + cost(current_node, neighbor)
        new_h = heuristic(neighbor, goal)
        new_f = new_g + new_h
        
        if new_g < g_score[neighbor]:
            g_score[neighbor] = new_g
            heappush(pq, (new_f, new_g, neighbor))
```

---

## Learning Conclusions

1. **Dijkstra** is suitable for:
   - Graphs with multiple goals
   - When all paths need to be explored
   - Applications requiring absolute optimal guarantee

2. **A*** is suitable for:
   - Pathfinding with clear objectives (games, robotics)
   - Large graphs/maps with many obstacles
   - Real-time applications requiring fast response

3. **Trade-offs:**
   - Dijkstra: Simple, reliable, but slow
   - A*: Fast, efficient, but requires good heuristic

---

## Author

**Besli Saut Marito Pakpahan**
- GitHub: [@BesliPakpahan](https://github.com/BesliPakpahan)

---

## References

1. Dijkstra, E. W. (1959). "A note on two problems in connexion with graphs"
2. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). "A Formal Basis for the Heuristic Determination of Minimum Cost Paths"
3. Russell, S., & Norvig, P. (2020). "Artificial Intelligence: A Modern Approach"

---

## License

MIT License - Free to use for educational purposes

---

**Note:** This program was created for learning pathfinding algorithms in the context of AI and Robotics.
