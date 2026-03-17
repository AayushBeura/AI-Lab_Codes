#include <stdio.h>
#include <limits.h>

char nodes[] = {'W','A','B','C','D','E','F'};
int n = 7;

int adj[7][7] = {
    {0,1,1,0,0,0,0},
    {0,0,0,1,0,0,0},
    {0,0,0,0,1,0,0},
    {0,0,0,0,0,0,0},
    {0,0,0,0,0,0,1},
    {0,0,0,0,0,0,0},
    {0,0,0,0,0,0,0}
};

// int h[7] = {7,6,4,3,2,5,0};
int h[7] = {8,2,6,1,7,4,0};
/* int h[7] = {8,2,6,1,7,4,0}; */


int visited[7], parent[7], open[7], openCount = 0;

int getIndex(char c){
    for(int i=0;i<n;i++)
        if(nodes[i]==c) return i;
    return -1;
}

int popMinFromOpen(){
    int min = INT_MAX, idx = -1, pos = -1;
    for(int i=0;i<openCount;i++){
        if(h[open[i]] < min){
            min = h[open[i]];
            idx = open[i];
            pos = i;
        }
    }
    for(int i=pos;i<openCount-1;i++)
        open[i] = open[i+1];
    openCount--;
    return idx;
}

void greedyBestFirst(char start, char goal){
    int s = getIndex(start), g = getIndex(goal);
    for(int i=0;i<n;i++){
        visited[i] = 0;
        parent[i] = -1;
    }
    open[openCount++] = s;
    printf("Expanded Nodes: ");
    while(openCount > 0){
        int current = popMinFromOpen();
        if(visited[current]) continue;
        visited[current] = 1;
        printf("%c", nodes[current]);
        if(current == g) break;
        printf(" -> ");
        for(int i=0;i<n;i++){
            if(adj[current][i] && !visited[i]){
                open[openCount++] = i;
                if(parent[i] == -1)
                    parent[i] = current;
            }
        }
    }
    if(!visited[g]){
        printf("\nPath Found: No path\n");
        return;
    }
    printf("\nPath Found: ");
    int path[7], k = 0, temp = g;
    while(temp != -1){
        path[k++] = temp;
        temp = parent[temp];
    }
    for(int i=k-1;i>=0;i--){
        printf("%c", nodes[path[i]]);
        if(i) printf(" -> ");
    }
    printf("\n");
}

int main(){
    char s,d;
    printf("Enter starting node: ");
    scanf("%c",&s);
    getchar();
    printf("Enter ending node: ");
    scanf("%c",&d);
    greedyBestFirst(s,d);
    return 0;
}
