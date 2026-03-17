#include <bits/stdc++.h>
using namespace std;

void dfs(int v, vector<int> adj[], int n){
    vector<int> vis(n+1, 0);
    vector<int> dfsres;
    vis[v]=1;
    stack<int> st;
    st.push(v);
    while (!st.empty()){
        int c = st.top();
        st.pop();
        dfsres.push_back(c);
        for (auto it: adj[c]){
            if (!vis[it]){
                st.push(it);
                vis[it]=1;
            }
        }
    }
    for (auto it: dfsres){
        cout << it << " ";
    }
    cout << endl;
}

int main(){
    int n,m;
    cin >> n >> m;
    vector<int> adj[n+1];
    for (int i=0;i<m;i++){
        int u, v;
        cin >> u >> v;

        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    cout << "DFS Traversal : ";
    dfs(1, adj, n);
    return 0;
}