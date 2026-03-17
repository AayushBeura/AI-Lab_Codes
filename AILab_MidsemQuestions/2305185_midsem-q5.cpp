#include <bits/stdc++.h>
using namespace std;

void greedy_bfs(vector<int> adj[], int n, vector<int>& h, int start, int goal) {
    vector<bool> visited(n, false);
    vector<int> parent(n, -1);
    vector<int> expanded;
    
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<pair<int,int>>> pq;
    
    pq.push({h[start], start});
    
    while(!pq.empty()) {
        int node = pq.top().second;
        pq.pop();
        
        if(visited[node]) continue;
        visited[node] = true;
        
        expanded.push_back(node);
        
        if(node == goal) break;
        
        for(int it : adj[node]) {
            if(!visited[it]) {
                pq.push({h[it], it});
                if(parent[it] == -1)
                    parent[it] = node;
            }
        }
    }
    
    if(!visited[goal]) {
        cout << "No Path Found\n";
        return;
    }
    
    cout << "Visited Nodes: ";
    for(int x : expanded) cout << x << " ";
    
    cout << "\nPath: ";
    vector<int> path;
    for(int v = goal; v != -1; v = parent[v])
        path.push_back(v);
    
    reverse(path.begin(), path.end());
    
    for(int x : path) cout << x << " ";
    cout << "\n";
}

int main() {
    int n, m;
    cin >> n >> m;
    
    vector<int> adj[n];
    for(int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    
    vector<int> h(n);
    cout << "Heuristic Values Now -- \n";
    for(int i = 0; i < n; i++)
        cin >> h[i];
    
    int start, goal;
    cout << "Start and End -\n";
    cin >> start >> goal;
    
    greedy_bfs(adj, n, h, start, goal);
    
    return 0;
}
