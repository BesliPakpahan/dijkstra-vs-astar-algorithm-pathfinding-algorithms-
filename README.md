# Perbandingan Algoritma Pathfinding: Dijkstra vs A*

Program ini membandingkan dua algoritma pathfinding populer: **Dijkstra's Algorithm** dan **A* (A-Star) Algorithm** dalam konteks pencarian jalur pada grid dengan obstacle.

**[English Version](README_EN.md)**

## Hasil Visualisasi

![Perbandingan Dijkstra vs A*](results/comparison.png)

## Tujuan

- Membandingkan performa waktu komputasi antara Dijkstra dan A*
- Menganalisis panjang jalur yang dihasilkan
- Memvisualisasikan proses pencarian jalur kedua algoritma

## Perbedaan Mendasar

### **Dijkstra's Algorithm**

**Konsep:**
- Algoritma pencarian jalur yang menjelajahi semua kemungkinan jalur dari titik start
- Menggunakan prinsip **Greedy** - memilih node dengan jarak terpendek dari start
- **Blind Search** - tidak mempertimbangkan arah menuju goal

**Cara Kerja:**
1. Mulai dari node start dengan cost 0
2. Eksplorasi semua tetangga dan hitung jarak dari start
3. Pilih node dengan jarak terkecil yang belum dikunjungi
4. Ulangi sampai mencapai goal
5. Menjelajahi **semua arah** tanpa mempertimbangkan posisi goal

**Kelebihan:**
- Selalu menemukan jalur terpendek (optimal)
- Cocok untuk graph dengan beberapa goal
- Reliable dan predictable

**Kekurangan:**
- Lambat karena menjelajahi banyak node yang tidak relevan
- Tidak efisien untuk graph besar
- Kompleksitas waktu: O((V + E) log V)

---

### **A* (A-Star) Algorithm**

**Konsep:**
- Algoritma pencarian jalur yang **terarah menuju goal**
- Menggunakan **heuristic function** untuk memperkirakan jarak ke goal
- **Informed Search** - cerdas dalam memilih arah eksplorasi

**Cara Kerja:**
1. Mulai dari node start
2. Untuk setiap node, hitung:
   - **g(n)** = jarak aktual dari start ke node n
   - **h(n)** = estimasi jarak dari node n ke goal (heuristic)
   - **f(n) = g(n) + h(n)** = total cost
3. Eksplorasi node dengan f(n) terkecil
4. Prioritas ke arah goal berdasarkan heuristic
5. Lebih **fokus** mencari jalur menuju goal

**Heuristic yang Digunakan:**
```python
h(n) = √((x_current - x_goal)² + (y_current - y_goal)²)
```
Euclidean distance - jarak garis lurus ke goal

**Kelebihan:**
- Jauh lebih cepat dari Dijkstra
- Tetap optimal jika heuristic admissible
- Efisien untuk graph besar
- Mengurangi jumlah node yang dieksplorasi

**Kekurangan:**
- Membutuhkan heuristic function yang baik
- Lebih kompleks untuk diimplementasikan
- Performa bergantung pada kualitas heuristic

---

## Perbandingan Performa

| Aspek | Dijkstra | A* |
|-------|----------|-----|
| **Kecepatan** | Lambat | Cepat |
| **Optimality** | Optimal | Optimal (dengan heuristic admissible) |
| **Eksplorasi Node** | Banyak | Sedikit (terarah) |
| **Kompleksitas Waktu** | O((V+E) log V) | O(b^d) tapi lebih efisien |
| **Kompleksitas Ruang** | O(V) | O(V) |
| **Heuristic** | Tidak perlu | Perlu |
| **Use Case** | Multiple goals, graph kecil | Single goal, graph besar |

### Hasil Eksperimen:

Berdasarkan running program dengan obstacle map yang sama:

```
HASIL PERBANDINGAN
================================================
Dijkstra - Waktu: 0.XXXX s | Panjang: XX.XX m
A*       - Waktu: 0.XXXX s | Panjang: XX.XX m
------------------------------------------------
A* lebih cepat X.XX kali dari Dijkstra
================================================
```

**Kesimpulan:**
- A* secara konsisten **lebih cepat** karena eksplorasi terarah
- Kedua algoritma menghasilkan **jalur dengan panjang sama** (optimal)
- A* sangat superior untuk pathfinding dengan satu tujuan jelas

---

## Cara Menjalankan

### Prasyarat:
```bash
pip install matplotlib numpy
```

### Eksekusi:
```bash
python compare_algorithms.py
```

### Output:
- Visualisasi side-by-side kedua algoritma
- Statistik waktu komputasi dan panjang jalur
- Perbandingan performa di terminal

---

## Struktur File

```
pathfinding-algorithms/
│
├── dijkstra.py            # Implementasi Dijkstra's Algorithm
├── astar_algorithm.py     # Implementasi A* Algorithm
├── compare_algorithms.py  # Program perbandingan
├── README.md             # Dokumentasi (Bahasa Indonesia)
├── README_EN.md          # Documentation (English)
└── results/              # Folder hasil visualisasi
    └── comparison.png
```

---

## Implementasi Teknis

### Dijkstra's Algorithm
```python
# Priority queue berdasarkan cost dari start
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
# Priority queue berdasarkan f(n) = g(n) + h(n)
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

## Kesimpulan Pembelajaran

1. **Dijkstra** cocok untuk:
   - Graph dengan multiple goals
   - Ketika semua jalur perlu dieksplorasi
   - Aplikasi yang membutuhkan garantesi optimal mutlak

2. **A*** cocok untuk:
   - Pathfinding dengan tujuan jelas (game, robotika)
   - Graph/map besar dengan banyak obstacle
   - Aplikasi real-time yang butuh respons cepat

3. **Trade-off:**
   - Dijkstra: Sederhana, reliable, tapi lambat
   - A*: Cepat, efisien, tapi butuh heuristic yang baik

---

## Penulis

**Besli Saut Marito Pakpahan**
- GitHub: [@BesliPakpahan](https://github.com/BesliPakpahan)

---

## Referensi

1. Dijkstra, E. W. (1959). "A note on two problems in connexion with graphs"
2. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). "A Formal Basis for the Heuristic Determination of Minimum Cost Paths"
3. Russell, S., & Norvig, P. (2020). "Artificial Intelligence: A Modern Approach"

---

## License

MIT License - Bebas digunakan untuk keperluan edukasi

---

**Catatan:** Program ini dibuat untuk keperluan pembelajaran algoritma pathfinding dalam konteks AI dan Robotika.
