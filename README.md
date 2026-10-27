# 🗺️ A* Robot Motion Planning & Interactive Path Visualizer

An interactive, web-based robot path planning application built with **Python**, **Streamlit**, and **NumPy**. This repository features a custom implementation of the **A* (A-Star) search algorithm* that calculates optimal grid-based trajectories while dynamically bypassing user-defined obstacles.

---

## 📊 System Demonstration

![A-Star Pathfinding Demo](assets/a_star_demo.gif)

---

## 🚀 Key Features

* **Custom A* Search Implementation:** Built from scratch using priority queues (`heapq`) and custom heuristic cost functions rather than third-party pathfinding libraries.
* **Interactive Grid Interface:** Dynamically place custom wall obstacles, assign start/goal coordinates, and trigger live path generation via a Streamlit web HMI.
* **Optimal Trajectory Computation:** Guarantees an optimal path on an occupancy grid by balancing path cost ($g(n)$) and estimated heuristic cost-to-go ($h(n)$).
* **Modular Architecture:** Decoupled structure separating core search logic (`planner.py`) from the frontend visualizer (`app.py`).

---

## 📐 Algorithmic Formulation

The **A* search algorithm** evaluates nodes in the occupancy grid using the cost function:

$$f(n) = g(n) + h(n)$$

Where:
* **g(n):** Exact movement cost from start node to current node $n$.
* **h(n):** Heuristic estimated cost from node $n$ to goal node.

### Manhattan Distance Heuristic
For a 4-connected grid motion model, heuristic $h(n)$ is computed using **Manhattan Distance**:

$$h(p_1, p_2) = |x_1 - x_2| + |y_1 - y_2|$$

Where $p_1 = (x_1, y_1)$ represents the current node coordinates and $p_2 = (x_2, y_2)$ represents the target goal node.

---

## 🛠️ Tech Stack & Dependencies

* **Language:** Python 3.10+
* **Frontend / HMI:** Streamlit
* **Numerical Processing:** NumPy
* **Data Structures:** `heapq` (Min-Priority Queue)

---

## 📦 Installation & Quickstart

```bash
# Clone repository
git clone https://github.com/michaelalabi1601-debug/Robot-Motion-Planning.git
cd Robot-Motion-Planning

# Install requirements
pip install -r requirements.txt

# Launch visualizer
streamlit run "A-Star Path Finding Visualizer/app.py"
```
## 💡Future Improvements
* **8-Connected Motion Model:** Integrate diagonal movements with Euclidean distance heuristics ($h(n) = \sqrt{\Delta x^2 + \Delta y^2}$)
* **Dynamic Cost Maps:** Implement weighted occupancy grids to simulate terrain traversal costs (e.g., mud, slopes)
* **D Lite / Any-Angle Pathfinding:** Extend to dynamic environments with real-time replanning capability for mobile robotics.

*Developed as part of advanced robotics and control systems portfolio projects.*