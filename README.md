# CS50 AI - Maze Solver

A clean Python implementation of classic search algorithms built during my journey through Harvard's CS50 Introduction to Artificial Intelligence with Python. 

This project demonstrates how AI agents navigate and solve grids using graph search structures. It parses a text-based grid, visualizes the exploration process, and computes the optimal path.

---

## 🚀 Solved Maze Preview

Here is how the Breadth-First Search (BFS) algorithm successfully finds the optimal path from start (**A**) to goal (**B**):

![Solved Maze Solution](<maze (1).png>)

---

## 🧠 Algorithms Implemented

The core agent logic supports two fundamental search strategies:
* **Depth-First Search (DFS):** Explores as deep as possible along each branch before backtracking. (Uses a *Stack* Frontier).
* **Breadth-First Search (BFS):** Explores all nodes at the present depth level before moving to the next level, guaranteeing the absolute shortest path. (Uses a *Queue* Frontier).

---

## 🛠️ How to Run

1. Make sure you have Python installed.
2. Clone or download this repository.
3. Open your terminal and execute the script by passing the maze text file:

```bash
python maze.py maze1.txt
