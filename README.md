# Graph Assignment (Python)

Data Structures and Algorithms - Master of Computer Engineering and Control Systems, Mansoura University

- Student: Eng. Zeyad Nabhan
- Instructor: Dr. Hanna Youssef

## Tasks

| Folder | What it does |
|---|---|
| `Task1_Graph_ADT` | Graph using an adjacency matrix, with a menu (directed/undirected, weighted/unweighted) |
| `Task2_DFS_BFS` | Reads `graph.txt`, runs DFS (recursive and stack) and BFS (queue), counts connected components |
| `Task3_City_Navigation` | Reads `cities.txt`, finds the shortest route between two cities using Dijkstra |

## How to run

Python 3 only, no extra libraries.

```
python Task1_Graph_ADT/main.py
python Task2_DFS_BFS/main.py
python Task3_City_Navigation/main.py
```

## File formats

`graph.txt`: first line is `vertices edges`, then one edge per line (`0 1`).

`cities.txt`: one road per line (`Cairo Giza 20`). City names are written without spaces.

## Tests

```
python test_graphs.py
```

## Presentation

[Graph_Assignment_Presentation.pdf](Graph_Assignment_Presentation.pdf)
