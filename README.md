# Intelligent Taxi Agent using Search Algorithms (BFS vs A*)

> **Author:** Rohit Malik | **Language:** Python | **Type:** Academic Project | **Purpose:** Portfolio & Educational

***

## Overview

An intelligent taxi agent built on the **Taxi-v3 environment** (Gymnasium) that applies both Breadth-First Search (BFS) and A* Search to solve a grid-based navigation problem. The agent must locate a passenger, navigate a 5x5 grid, and deliver them to a destination while minimising steps and maximising rewards.

The project provides a direct, empirical comparison between uninformed and informed search strategies in terms of efficiency, optimality, and computational cost.

***

## Project Objective

The goal is to compare how BFS and A* perform when solving a structured environment problem - analysing path length, execution time, and reward outcomes across multiple simulation runs to understand the trade-offs between uninformed and heuristic-guided search.

***

## Environment Details

| Property | Value |
|---|---|
| **Environment** | Gymnasium Taxi-v3 |
| **Grid Size** | 5x5 |
| **Available Actions** | Move North, South, East, West - Pickup, Dropoff |
| **Objective** | Minimise steps taken, maximise total reward |

***

## Algorithms Implemented

### Breadth-First Search (BFS)
- Explores all states level by level before moving deeper
- Guarantees the shortest path in an unweighted environment
- Computationally expensive due to large frontier expansion

### A* Search
- Uses Manhattan distance as the heuristic function
- Combines actual path cost with estimated remaining distance: `f(n) = g(n) + h(n)`
- Significantly more efficient than BFS by prioritising promising paths

***

## Key Features

| Feature | Description |
|---|---|
| **BFS Implementation** | Uninformed search using a deque-based queue |
| **A* Implementation** | Heuristic-guided search using a priority queue (heapq) |
| **Manhattan Distance Heuristic** | Estimates remaining distance to goal state |
| **Taxi-v3 Simulation** | Full interaction with the Gymnasium environment |
| **Multi-Run Evaluation** | Performance measured across multiple simulation runs |
| **Algorithm Comparison** | Side-by-side metrics for both algorithms |

***

## Performance Evaluation

Both algorithms are evaluated using the following metrics:

| Metric | Description |
|---|---|
| **Average Path Length** | Mean number of steps taken to complete the task |
| **Execution Time** | Total computation time per run |
| **Total Steps** | Cumulative steps across all simulation runs |
| **Total Reward** | Cumulative reward score across all runs |
| **Success Rate** | Percentage of runs completed successfully |

***

## Results Summary

| Metric | BFS | A* |
|---|---|---|
| Path Length | Longer | Shorter |
| Execution Time | Higher | Lower |
| States Explored | More | Fewer |
| Total Reward | Lower | Higher |
| Success Rate | 100% | 100% |

A* consistently outperformed BFS across all efficiency metrics while both algorithms maintained a 100% success rate across all simulations.

***

## Repository Structure

```
intelligent-taxi-agent-search-ai/
│
├── src/
│   └── taxi_agent.py              # BFS and A* agent implementation
│
├── report/
│   └── intelligent-taxi-agent-report.pdf    # Full analysis and results
│
└── README.md
```

***

## How to Run

**Install dependencies:**

```bash
pip install gymnasium numpy
```

**Run the agent:**

```bash
python taxi_agent.py
```

**When prompted:**

```
Select algorithm:
  1 - BFS (Breadth-First Search)
  2 - A* Search

Enter number of simulation runs: [your input]
```

***

## Technologies Used





| Category | Tools / Libraries |
|---|---|
| **Language** | Python |
| **Environment** | Gymnasium (Taxi-v3) |
| **Data Structures** | Deque (BFS queue), Heapq (A* priority queue) |
| **Numerical** | NumPy |

***

## Key Concepts Demonstrated

| Concept | Application |
|---|---|
| **Search Algorithms** | BFS and A* implemented from scratch on a real environment |
| **State Space Representation** | Encoding taxi position, passenger location, and destination as state tuples |
| **Heuristic Functions** | Manhattan distance to guide A* towards the goal efficiently |
| **Pathfinding** | Navigating a constrained grid world with structured actions |
| **Performance Analysis** | Quantitative comparison of algorithm efficiency across metrics |
| **RL Environment Interaction** | Interfacing with Gymnasium API for state observation and action execution |

***

## My Role

Both BFS and A* algorithms were designed and implemented independently, including the state representation logic, heuristic function, and performance evaluation framework. Results were analysed across multiple simulation runs to draw meaningful comparisons between the two approaches.

***

## Future Improvements

- [ ] Add Q-Learning or Deep Q-Network (DQN) as a third comparison approach
- [ ] Improve the heuristic function to account for pickup and dropoff sequencing
- [ ] Add a graphical visualisation of the agent navigating the grid
- [ ] Extend the environment to larger or custom grid configurations

***

## Usage & Credit

This project is shared for **portfolio and educational purposes**. If you use or reference any part of this work, please provide appropriate credit to the author.

***

## Author

**Rohit Malik**
- Email: rohitmalik180904@gmail.com
- GitHub: [RohitMalik7](https://github.com/RohitMalik7)
