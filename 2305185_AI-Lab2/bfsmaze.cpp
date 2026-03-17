#include <iostream>
#include <vector>
#include <queue>
#include <string>
#include <algorithm>
#include <time.h>

using namespace std;

int dx[4] = {1, 0, -1, 0};
int dy[4] = {0, 1, 0, -1};
char dir[4] = {'D', 'R', 'U', 'L'};

vector<vector<int>> randMaze(int n) {
    srand(time(0));
    vector<vector<int>> maze(n, vector<int>(n));

    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            maze[i][j] = rand() % 3 == 0 ? 0 : 1;

    maze[0][0] = 1;
    maze[n-1][n-1] = 1;

    return maze;
}

int main() {
    int n;
    cout << "Enter maze size: ";
    cin >> n;

    vector<vector<int>> maze = randMaze(n);

    cout << "\nGenerated Maze:\n";
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++)
            cout << maze[i][j] << " ";
        cout << endl;
    }

    int sx, sy, ex, ey;
    cout << "\nEnter start (x y): ";
    cin >> sx >> sy;
    cout << "Enter end (x y): ";
    cin >> ex >> ey;

    if (maze[sx][sy] == 0 || maze[ex][ey] == 0) {
        cout << "Invalid start or end\n";
        return 0;
    }

    vector<vector<int>> dist(n, vector<int>(n, -1));
    vector<vector<char>> parent(n, vector<char>(n, '?'));

    queue<pair<int,int>> q;
    q.push(make_pair(sx, sy));
    dist[sx][sy] = 0;

    // BFS traversal
    while (!q.empty()) {
        int x = q.front().first;
        int y = q.front().second;
        q.pop();

        for (int i = 0; i < 4; i++) {
            int nx = x + dx[i];
            int ny = y + dy[i];

            if (nx >= 0 && nx < n && ny >= 0 && ny < n &&
                maze[nx][ny] == 1 && dist[nx][ny] == -1) {

                dist[nx][ny] = dist[x][y] + 1;
                parent[nx][ny] = dir[i];
                q.push(make_pair(nx, ny));
            }
        }
    }

    if (dist[ex][ey] == -1) {
        cout << "\nNo path exists.\n";
        return 0;
    }

    // Reconstruct shortest path
    string path = "";
    int x = ex, y = ey;

    while (x != sx || y != sy) {
        char d = parent[x][y];
        path += d;

        if (d == 'D') x--;
        else if (d == 'U') x++;
        else if (d == 'R') y--;
        else if (d == 'L') y++;
    }

    reverse(path.begin(), path.end());

    cout << "\nShortest path using BFS:\n";
    cout << path << " (length = " << path.length() << ")\n";

    return 0;
}
