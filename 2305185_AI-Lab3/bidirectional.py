import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
import random
import time

n = 9
delay = 0.01
start = (0,0)
goal = (n-1,n-1)

def randMaze(n):
    maze = [[1 if random.randint(0,2) else 0 for _ in range(n)] for _ in range(n)]
    maze[0][0] = 1
    maze[n-1][n-1] = 1

    x = y = 0
    while x != n-1 or y != n-1:
        maze[x][y] = 1
        if x < n-1 and (y == n-1 or random.randint(0,1) == 0):
            x += 1
        else:
            y += 1
    return maze

maze = randMaze(n)

G = nx.Graph()
for i in range(n):
    for j in range(n):
        if maze[i][j] == 1:
            G.add_node((i,j))
            for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
                ni,nj = i+dx, j+dy
                if 0<=ni<n and 0<=nj<n and maze[ni][nj] == 1:
                    G.add_edge((i,j),(ni,nj))

pos = {(i,j):(j,-i) for i,j in G.nodes()}

if goal not in G.nodes():
    print("Goal not reachable!")
    exit()

q_bfs = deque([start])
visited_bfs = {start}
parent_bfs = {start: None}
bfs_done = False
bfs_time = 0
bfs_start_time = time.time()

stack_dfs = [start]
visited_dfs = {start}
parent_dfs = {start: None}
dfs_done = False
dfs_time = 0
dfs_start_time = time.time()

qs = deque([start])
qg = deque([goal])
vs = {start}
vg = {goal}
parent_s = {start: None}
parent_g = {goal: None}
meet = None
bi_done = False
bi_time = 0
bi_start_time = time.time()

plt.ion()
fig, axes = plt.subplots(1, 3, figsize=(20,6))
ax1, ax2, ax3 = axes

iteration = 0
while (not bfs_done or not dfs_done or not bi_done):
    iteration += 1

    if not bfs_done:
        if q_bfs:
            node = q_bfs.popleft()
            for nei in G.neighbors(node):
                if nei not in visited_bfs:
                    visited_bfs.add(nei)
                    parent_bfs[nei] = node
                    q_bfs.append(nei)
                    if nei == goal:
                        bfs_done = True
                        bfs_time = time.time() - bfs_start_time
        else:
            bfs_done = True
            bfs_time = time.time() - bfs_start_time

    if not dfs_done:
        if stack_dfs:
            node = stack_dfs.pop()
            if node == goal:
                dfs_done = True
                dfs_time = time.time() - dfs_start_time
            else:
                for nei in G.neighbors(node):
                    if nei not in visited_dfs:
                        visited_dfs.add(nei)
                        parent_dfs[nei] = node
                        stack_dfs.append(nei)
        else:
            dfs_done = True
            dfs_time = time.time() - dfs_start_time

    if not bi_done and not meet:
        if qs and qg:
            if qs:
                x = qs.popleft()
                for nei in G.neighbors(x):
                    if nei in vg:
                        if nei not in parent_s:
                            parent_s[nei] = x
                        meet = nei
                        bi_done = True
                        bi_time = time.time() - bi_start_time
                        break
                    if nei not in vs:
                        vs.add(nei)
                        parent_s[nei] = x
                        qs.append(nei)

            if not meet and qg:
                y = qg.popleft()
                for nei in G.neighbors(y):
                    if nei in vs:
                        if nei not in parent_g:
                            parent_g[nei] = y
                        meet = nei
                        bi_done = True
                        bi_time = time.time() - bi_start_time
                        break
                    if nei not in vg:
                        vg.add(nei)
                        parent_g[nei] = y
                        qg.append(nei)
        else:
            bi_done = True
            bi_time = time.time() - bi_start_time

    ax1.clear()
    nx.draw(G, pos, ax=ax1,
            node_color=["blue" if v in visited_bfs else "lightgray" for v in G.nodes()],
            node_size=200, with_labels=False)
    nx.draw_networkx_nodes(G, pos, nodelist=[start], node_color="green", node_size=200, ax=ax1)
    nx.draw_networkx_nodes(G, pos, nodelist=[goal], node_color="red", node_size=200, ax=ax1)
    
    bfs_current_time = time.time() - bfs_start_time if not bfs_done else bfs_time
    ax1.set_title(f"BFS\nNodes: {len(visited_bfs)} | Time: {bfs_current_time:.3f}s", fontsize=11)
    ax1.axis("off")

    ax2.clear()
    nx.draw(G, pos, ax=ax2,
            node_color=["orange" if v in visited_dfs else "lightgray" for v in G.nodes()],
            node_size=200, with_labels=False)
    nx.draw_networkx_nodes(G, pos, nodelist=[start], node_color="green", node_size=200, ax=ax2)
    nx.draw_networkx_nodes(G, pos, nodelist=[goal], node_color="red", node_size=200, ax=ax2)
    
    dfs_current_time = time.time() - dfs_start_time if not dfs_done else dfs_time
    ax2.set_title(f"DFS\nNodes: {len(visited_dfs)} | Time: {dfs_current_time:.3f}s", fontsize=11)
    ax2.axis("off")

    ax3.clear()
    nx.draw(G, pos, ax=ax3,
            node_color=[
                ("yellow" if v==meet else
                "blue" if v in vs else
                "purple" if v in vg else
                "lightgray")
                for v in G.nodes()],
            node_size=200, with_labels=False)
    nx.draw_networkx_nodes(G, pos, nodelist=[start], node_color="green", node_size=200, ax=ax3)
    nx.draw_networkx_nodes(G, pos, nodelist=[goal], node_color="red", node_size=200, ax=ax3)
    
    bi_current_time = time.time() - bi_start_time if not bi_done else bi_time
    total_bi_visited = len(vs) + len(vg) - 1
    ax3.set_title(f"Bi-Directional BFS\nNodes: {total_bi_visited} | Time: {bi_current_time:.3f}s", fontsize=11)
    ax3.axis("off")

    plt.tight_layout()
    plt.pause(delay)

    if iteration > 1000:
        break

path_bfs = []
if goal in parent_bfs:
    cur = goal
    while cur is not None:
        path_bfs.append(cur)
        cur = parent_bfs[cur]
    path_bfs.reverse()

path_dfs = []
if goal in parent_dfs:
    cur = goal
    while cur is not None:
        path_dfs.append(cur)
        cur = parent_dfs[cur]
    path_dfs.reverse()

path_bi = []
if meet is not None:
    path_s_nodes = []
    cur = meet
    while cur is not None:
        path_s_nodes.append(cur)
        cur = parent_s.get(cur)
    path_s_nodes.reverse()
    
    path_g_nodes = []
    cur = parent_g.get(meet)
    while cur is not None:
        path_g_nodes.append(cur)
        cur = parent_g.get(cur)
    
    path_bi = path_s_nodes + path_g_nodes

ax1.clear()
nx.draw(G, pos, ax=ax1,
        node_color=["black" if v in path_bfs else "lightgray" for v in G.nodes()],
        node_size=200, with_labels=False)
nx.draw_networkx_nodes(G, pos, nodelist=[start], node_color="green", node_size=200, ax=ax1)
nx.draw_networkx_nodes(G, pos, nodelist=[goal], node_color="red", node_size=200, ax=ax1)
ax1.set_title(f"BFS – Path: {len(path_bfs)}\nNodes: {len(visited_bfs)} | Time: {bfs_time:.3f}s", fontsize=11)
ax1.axis("off")

ax2.clear()
nx.draw(G, pos, ax=ax2,
        node_color=["black" if v in path_dfs else "lightgray" for v in G.nodes()],
        node_size=200, with_labels=False)
nx.draw_networkx_nodes(G, pos, nodelist=[start], node_color="green", node_size=200, ax=ax2)
nx.draw_networkx_nodes(G, pos, nodelist=[goal], node_color="red", node_size=200, ax=ax2)
ax2.set_title(f"DFS – Path: {len(path_dfs)}\nNodes: {len(visited_dfs)} | Time: {dfs_time:.3f}s", fontsize=11)
ax2.axis("off")

ax3.clear()
nx.draw(G, pos, ax=ax3,
        node_color=["black" if v in path_bi else "lightgray" for v in G.nodes()],
        node_size=200, with_labels=False)
nx.draw_networkx_nodes(G, pos, nodelist=[start], node_color="green", node_size=200, ax=ax3)
nx.draw_networkx_nodes(G, pos, nodelist=[goal], node_color="red", node_size=200, ax=ax3)
ax3.set_title(f"Bi-BFS – Path: {len(path_bi)}\nNodes: {len(vs) + len(vg) - 1} | Time: {bi_time:.3f}s", fontsize=11)
ax3.axis("off")

plt.tight_layout()
plt.ioff()
plt.show()
