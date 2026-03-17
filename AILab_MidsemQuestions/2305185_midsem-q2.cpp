#include <bits/stdc++.h>
using namespace std;

void dls(vector<int> adj[], int n, int maxLimit, int start, int goal){
    vector<bool> visited(n, false);
    vector<int> parent(n, -1);

    stack<pair<int,int>> st;
    st.push({0, start});
    visited[start] = true;

    while(!st.empty()) {
        int depth = st.top().first;
        int node = st.top().second;
        st.pop();

        if(node == goal) break;

        if(depth >= maxLimit) continue;

        for(int it : adj[node]) {
            if(!visited[it]) {
                visited[it] = true;
                parent[it] = node;
                st.push({depth+1, it});
            }
        }
    }

    if(!visited[goal]) {
        cout << "Not found\n";
    }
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

    int start, goal, limit;
    cin >> start >> goal >> limit;

    dls(adj, n, limit, start, goal);

    return 0;
}
