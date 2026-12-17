#include <iostream>
#include <vector>
#include <queue>
using namespace std;

// Breadth-First Search: visits level by level using a queue
void BFS(const vector<vector<int>>& graph, int start) {
    vector<bool> visited(graph.size(), false);
    queue<int> q;

    visited[start] = true;
    q.push(start);

    while (!q.empty()) {
        int u = q.front();
        q.pop();
        cout << u << " ";

        for (int v : graph[u]) {
            if (!visited[v]) {
                visited[v] = true;
                q.push(v);
            }
        }
    }
}

// Depth-First Search: goes as deep as possible, then backtracks
void DFS(const vector<vector<int>>& graph, int u, vector<bool>& visited) {
    visited[u] = true;
    cout << u << " ";

    for (int v : graph[u]) {
        if (!visited[v]) {
            DFS(graph, v, visited);
        }
    }
}

int main() {
    int n, e;
    cout << "Enter number of vertices and edges: ";
    if (!(cin >> n >> e) || n <= 0 || e < 0) {
        cout << "Invalid input\n";
        return 1;
    }

    vector<vector<int>> graph(n);
    cout << "Enter each edge as two vertices (0 to " << n - 1 << "):\n";
    for (int i = 0; i < e; i++) {
        int u, v;
        if (!(cin >> u >> v) || u < 0 || u >= n || v < 0 || v >= n) {
            cout << "Invalid edge\n";
            return 1;
        }
        graph[u].push_back(v);
        graph[v].push_back(u);  // undirected graph
    }

    int start;
    cout << "Enter starting vertex: ";
    if (!(cin >> start) || start < 0 || start >= n) {
        cout << "Invalid starting vertex\n";
        return 1;
    }

    cout << "BFS traversal: ";
    BFS(graph, start);

    cout << "\nDFS traversal: ";
    vector<bool> visited(n, false);
    DFS(graph, start, visited);
    cout << endl;

    return 0;
}