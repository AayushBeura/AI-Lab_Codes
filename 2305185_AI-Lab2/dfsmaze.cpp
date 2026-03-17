#include <iostream>
#include <vector>
#include <string>
#include <set>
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

    int x = 0, y = 0;
    while (x < n-1 || y < n-1) {
        maze[x][y] = 1;
        if (x < n-1 && (y == n-1 || rand() % 2 == 0))
            x++;
        else
            y++;
    }
    return maze;
}

void dfsAllPaths(int x, int y, int ex, int ey, vector<vector<int>>& maze,
                 vector<vector<int>>& vis, string path,
                 vector<string>& allPaths, int n) {

    if (x == ex && y == ey) {
        allPaths.push_back(path);
        return;
    }

    vis[x][y] = 1;

    for (int i = 0; i < 4; i++) {
        int nx = x + dx[i];
        int ny = y + dy[i];

        if (nx >= 0 && nx < n && ny >= 0 && ny < n &&
            maze[nx][ny] == 1 && !vis[nx][ny]) {
            dfsAllPaths(nx, ny, ex, ey, maze, vis,
                        path + dir[i], allPaths, n);
        }
    }

    vis[x][y] = 0; // backtrack
}

int main() {
    int n;
    cout << "Enter maze size: ";
    cin >> n;

    vector<vector<int>> maze = randMaze(n);

    cout << "\nGenerated Maze:\n";
    for (auto &r : maze) {
        for (int v : r) cout << v << " ";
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

    vector<vector<int>> vis(n, vector<int>(n, 0));
    vector<string> allPaths;

    dfsAllPaths(sx, sy, ex, ey, maze, vis, "", allPaths, n);

    if (allPaths.empty()) {
        cout << "\nNo path exists.\n";
        return 0;
    }

    cout << "\nALL PATHS:\n";
    for (int i = 0; i < allPaths.size(); i++) {
        cout << i + 1 << ". " << allPaths[i]
             << " (len=" << allPaths[i].length() << ")\n";
    }

    int minLen = allPaths[0].length();
    for (auto &p : allPaths)
        minLen = min(minLen, (int)p.length());

    string shortest = "";
    for (auto &p : allPaths) {
        if (p.length() == minLen) {
            shortest = p;
            break;
        }
    }

    cout << "\nShortest path:\n";
    cout << shortest << " (length: " << shortest.length() << ")" << endl;

    return 0;
}
