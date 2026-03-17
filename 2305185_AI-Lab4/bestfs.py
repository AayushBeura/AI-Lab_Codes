import networkx as nx
import matplotlib.pyplot as plt
import random
import time
import heapq

n = 9
delay = 0.07
start = (0, 0)

def randMaze(n):
    maze = [[1 if random.randint(0, 2) else 0 for _ in range(n)] for _ in range(n)]

    maze[0][0] = 1 

    x = y = 0
    while x != n - 1 or y != n - 1:
        maze[x][y] = 1
        if x < n - 1 and (y == n - 1 or random.randint(0, 1) == 0):
            x += 1
        else:
            y += 1

    return maze

maze = randMaze(n)

print("\nMaze Layout:")
print("S = Start, # = Wall, . = Path\n")

for i in range(n):
    for j in range(n):
        if (i, j) == start:
            print("S", end=" ")
        elif maze[i][j] == 0:
            print("#", end=" ")
        else:
            print(".", end=" ")
    print()

while True:
    try:
        tx, ty = map(int, input("\nEnter treasure position (row col): ").split())
        if not (0 <= tx < n and 0 <= ty < n):
            print("Out of bounds. Try again.")
        elif maze[tx][ty] == 0:
            print("That is a wall. Choose a path cell.")
        elif (tx, ty) == start:
            print("Treasure cannot be at start.")
        else:
            maze[tx][ty] = 2
            treasure = (tx, ty)
            break
    except:
        print("Invalid input. Enter two integers.")

print(f"\nTreasure placed at {treasure}")
input("Press ENTER to start Best-First Search animation...")

G = nx.Graph()
for i in range(n):
    for j in range(n):
        if maze[i][j] != 0:
            G.add_node((i, j))
            for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                ni, nj = i + dx, j + dy
                if 0 <= ni < n and 0 <= nj < n and maze[ni][nj] != 0:
                    G.add_edge((i, j), (ni, nj))

pos = {(i, j): (j, -i) for i, j in G.nodes()}

# ---------------- MANHATTAN HEURISTIC ----------------
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# ---------------- BEST FIRST SEARCH ----------------
pq = []
heapq.heappush(pq, (heuristic(start, treasure), start))

visited = set()
parent = {start: None}
found = False
start_time = time.time()

plt.ion()
fig, ax = plt.subplots(figsize=(7, 7))

while pq and not found:
    _, node = heapq.heappop(pq)

    if node in visited:
        continue

    visited.add(node)

    if node == treasure:
        found = True
        break

    for nei in G.neighbors(node):
        if nei not in visited:
            parent[nei] = node
            heapq.heappush(pq, (heuristic(nei, treasure), nei))

    ax.clear()
    nx.draw(
        G, pos, ax=ax,
        node_color=[
            "gold" if v == treasure else
            "blue" if v in visited else
            "lightgray"
            for v in G.nodes()
        ],
        node_size=300,
        with_labels=False
    )
    nx.draw_networkx_nodes(G, pos, nodelist=[start], node_color="green", node_size=350, ax=ax)
    nx.draw_networkx_nodes(G, pos, nodelist=[treasure], node_color="gold", node_size=350, ax=ax)

    ax.set_title(
        f"Greedy Best-First Search\nVisited: {len(visited)} | Time: {time.time()-start_time:.3f}s",
        fontsize=12
    )
    ax.axis("off")
    plt.pause(delay)

path = []
if found:
    cur = treasure
    while cur:
        path.append(cur)
        cur = parent[cur]
    path.reverse()

ax.clear()
nx.draw(
    G, pos, ax=ax,
    node_color=[
        "black" if v in path else
        "gold" if v == treasure else
        "lightgray"
        for v in G.nodes()
    ],
    node_size=300,
    with_labels=False
)
nx.draw_networkx_nodes(G, pos, nodelist=[start], node_color="green", node_size=350, ax=ax)
nx.draw_networkx_nodes(G, pos, nodelist=[treasure], node_color="gold", node_size=350, ax=ax)

ax.set_title(
    f"Best-First Search Path Length: {len(path)}\nTotal Visited: {len(visited)}",
    fontsize=12
)
ax.axis("off")

plt.ioff()
plt.show()
