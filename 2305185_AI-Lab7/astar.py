import networkx as nx
import matplotlib.pyplot as plt
import random
import time
import heapq
from collections import deque

print("Roll Number: 2305185 [Aayush Beura]")

n = 10
delay = 0.001
seed = None

if seed:
    random.seed(seed)

# ---------------- MAZE GENERATION ----------------
def randMaze(n):
    maze = [[1 if random.random() > 0.3 else 0 for _ in range(n)] for _ in range(n)]
    maze[0][0] = 1
    x, y = 0, 0
    while x != n - 1 or y != n - 1:
        maze[x][y] = 1
        if x < n - 1 and (y == n - 1 or random.randint(0, 1) == 0):
            x += 1
        else:
            y += 1
    maze[n - 1][n - 1] = 1
    return maze

maze = randMaze(n)
start = (0, 0)

print("Generating Graph...")
G = nx.grid_2d_graph(n, n)

nodes_to_remove = []
for i in range(n):
    for j in range(n):
        if maze[i][j] == 0:
            nodes_to_remove.append((i, j))
G.remove_nodes_from(nodes_to_remove)

pos = {(i, j): (j, -i) for i, j in G.nodes()}

# ---------------- INPUT GOAL ----------------
print("\n" + "-" * 20)
for i in range(n):
    row = ""
    for j in range(n):
        if (i, j) == start:
            row += "S "
        else:
            row += ". " if maze[i][j] else "# "
    print(row)
print("-" * 20)

while True:
    try:
        val = input(f"Enter goal (row col) [default {n-1} {n-1}]: ")
        if not val:
            treasure = (n - 1, n - 1)
        else:
            tx, ty = map(int, val.split())
            treasure = (tx, ty)

        if treasure in G.nodes():
            break
        print("Invalid: That location is a wall or out of bounds.")
    except:
        print("Invalid format. Use: row col")

print(f"Goal set to {treasure}")

# ---------------- HEURISTIC ----------------
def h(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# ---------------- BFS STATE ----------------
bfs_q = deque([start])
bfs_parent = {start: None}
bfs_visited = {start}
bfs_steps = 0
bfs_done = False
bfs_exec_time = None   # <-- ADDED

# ---------------- A* STATE ----------------
astar_open = [(h(start, treasure), 0, start)]
astar_g = {start: 0}
astar_parent = {start: None}
astar_closed = set()
astar_steps = 0
astar_done = False
astar_counter = 0
astar_exec_time = None  # <-- ADDED

# ---------------- PLOTTING SETUP ----------------
plt.ion()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))
fig.suptitle("2305185", fontsize=20, fontweight="bold")
plt.subplots_adjust(top=0.88)

start_time = time.time()

# ---------------- ANIMATION LOOP ----------------
while not (bfs_done and astar_done):

    # --- BFS STEP ---
    if bfs_q and not bfs_done:
        curr = bfs_q.popleft()
        bfs_steps += 1

        if curr == treasure:
            bfs_done = True
            if bfs_exec_time is None:
                bfs_exec_time = time.time() - start_time
        else:
            for nei in G.neighbors(curr):
                if nei not in bfs_visited:
                    bfs_visited.add(nei)
                    bfs_parent[nei] = curr
                    bfs_q.append(nei)
    elif not bfs_q:
        bfs_done = True

    # --- A* STEP ---
    moved_astar = False
    while astar_open and not astar_done and not moved_astar:
        _, _, curr = heapq.heappop(astar_open)

        if curr in astar_closed:
            continue

        astar_closed.add(curr)
        astar_steps += 1
        moved_astar = True

        if curr == treasure:
            astar_done = True
            if astar_exec_time is None:
                astar_exec_time = time.time() - start_time
        else:
            for nei in G.neighbors(curr):
                if nei in astar_closed:
                    continue

                tent_g = astar_g[curr] + 1
                if tent_g < astar_g.get(nei, float('inf')):
                    astar_parent[nei] = curr
                    astar_g[nei] = tent_g
                    astar_counter += 1
                    f = tent_g + h(nei, treasure)
                    heapq.heappush(astar_open, (f, astar_counter, nei))

    if not astar_open:
        astar_done = True

    elapsed = time.time() - start_time

    for ax, title, visited, frontier, done, steps, etime in [
        (ax1, "BFS (Breadth-First)", bfs_visited, list(bfs_q), bfs_done, bfs_steps, bfs_exec_time),
        (ax2, "A* (Heuristic)", astar_closed, [x[2] for x in astar_open], astar_done, astar_steps, astar_exec_time)
    ]:
        ax.clear()

        node_colors = []
        for v in G.nodes():
            if v == start:
                node_colors.append("lime")
            elif v == treasure:
                node_colors.append("gold")
            elif v in visited:
                node_colors.append("skyblue")
            elif v in frontier:
                node_colors.append("orange")
            else:
                node_colors.append("#eeeeee")

        nx.draw(G, pos, ax=ax, node_color=node_colors, node_size=150, with_labels=False)
        nx.draw_networkx_nodes(G, pos, [start], node_color="lime", node_size=200, ax=ax)
        nx.draw_networkx_nodes(G, pos, [treasure], node_color="gold", node_size=200, ax=ax)

        exec_text = f"\nExecution Time: {etime:.4f}s" if done and etime else ""
        status = "COMPLETE" if done else "SEARCHING..."

        ax.set_title(
            f"{title}\n{status}\nSteps: {steps}{exec_text}",
            fontsize=11,
            fontweight="bold"
        )
        ax.axis("off")

    plt.pause(delay)

# ---------------- FINAL PATH DRAW ----------------
def reconstruct_path(parents, current):
    path = []
    while current:
        path.append(current)
        current = parents.get(current)
    return path[::-1]

bfs_final_path = reconstruct_path(bfs_parent, treasure) if treasure in bfs_parent else []
astar_final_path = reconstruct_path(astar_parent, treasure) if treasure in astar_parent else []

for ax, path, title, steps, etime in [
    (ax1, bfs_final_path, "BFS Final Result", bfs_steps, bfs_exec_time),
    (ax2, astar_final_path, "A* Final Result", astar_steps, astar_exec_time),
]:
    ax.clear()
    nx.draw(G, pos, ax=ax, node_color="#eeeeee", node_size=150, with_labels=False)

    if path:
        nx.draw_networkx_nodes(G, pos, path, node_color="black", node_size=150, ax=ax)
        nx.draw_networkx_edges(G, pos, list(zip(path, path[1:])), edge_color="black", width=2, ax=ax)

    nx.draw_networkx_nodes(G, pos, [start], node_color="lime", node_size=200, ax=ax)
    nx.draw_networkx_nodes(G, pos, [treasure], node_color="gold", node_size=200, ax=ax)

    ax.set_title(
        f"{title}\nPath Length: {len(path)} | Steps: {steps}\nExecution Time: {etime:.4f}s",
        fontsize=11,
        fontweight="bold"
    )
    ax.axis("off")

plt.ioff()
plt.show()
