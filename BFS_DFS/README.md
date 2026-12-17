PART 1: ALGORITHMS

ALGORITHM 1: BREADTH-FIRST SEARCH (BFS)

Description: Breadth-First Search is a graph traversal algorithm that visits a starting vertex first, then visits its unvisited neighbours, followed by the neighbours at the next level. It uses a queue (First In, First Out).

 BFS(Graph, Start)

1. Create an empty queue Q.
2. Mark all vertices as unvisited.
3. Mark Start as visited.
4. Insert Start into Q.
5. WHILE Q is not empty:
   a. Remove the front vertex from Q.
   b. Print the removed vertex.
   c. FOR each neighbour of the removed vertex:
      IF neighbour is not visited:
         i. Mark neighbour as visited.
         ii. Insert neighbour into Q.

6. END WHILE
7. STOP.


ALGORITHM 2: DEPTH-FIRST SEARCH(DFS)

Description: Depth-First Search is a graph traversal algorithm that starts at a selected vertex and explores one path as far as possible before backtracking. This implementation uses recursion (the function calls itself).

DFS(Graph, Vertex)

1. Mark Vertex as visited.
2. Print Vertex.
3. FOR each neighbour of Vertex:
   IF neighbour is not visited:
      Call DFS(Graph, neighbour).

4. STOP.


PART 2: C++ PROGRAM

The main.cpp file implements both algorithms using an undirected graph represented by an adjacency list.
- BFS uses a queue.
- DFS uses recursion.
- A visited list prevents a vertex from being visited more than once.
- Vertices are numbered from 0 to V-1.


PART 3: TIME COMPLEXITY

For an adjacency-list representation:
- BFS: O(V + E)
- DFS: O(V + E)
Where V is the number of vertices and E is the number of edges.


PART 4: CONCLUSION

BFS and DFS are graph traversal algorithms. BFS visits vertices level by level using a queue, while DFS explores a path deeply before backtracking, using recursion in this program. Both algorithms are useful in graph problems such as network traversal and pathfinding.