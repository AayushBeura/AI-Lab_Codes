import networkx as nx
import matplotlib.pyplot as plt
import heapq
from collections import deque

def create_graph():
    G = nx.Graph()
    edges = [
        ('A','B',1), ('A','C',10),
        ('B','D',2), ('B','E',10),
        ('C','F',8), ('C','G',10),
        ('D','H',1), ('E','I',10),
        ('F','J',20), ('G','K',10)
    ]
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)
    return G

# -----------------------------
# Draw
# -----------------------------
def draw(ax, G, pos, visited, current, path, title):
    ax.clear()
    edge_labels = nx.get_edge_attributes(G, 'weight')

    colors = []
    for n in G.nodes():
        if n == current:
            colors.append('orange')
        elif path and n in path:
            colors.append('green')
        elif n in visited:
            colors.append('lightblue')
        else:
            colors.append('lightgray')

    nx.draw(G, pos, ax=ax, with_labels=True,
            node_color=colors, node_size=800)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax)
    ax.set_title(title)

# -----------------------------
# Side-by-side comparison
# -----------------------------
def compare_search(G, start, goal):
    pos = nx.spring_layout(G, seed=42)

    bfs_q = deque([(start, [start])])
    bfs_visited = set()
    bfs_path = None
    bfs_steps = 0

    ucs_pq = [(0, start, [start])]
    ucs_visited = set()
    ucs_path = None
    ucs_cost = 0
    ucs_steps = 0

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    while bfs_q or ucs_pq:

        # ---------- BFS ----------
        bfs_current = None
        if bfs_q and bfs_path is None:
            node, path = bfs_q.popleft()
            if node not in bfs_visited:
                bfs_visited.add(node)
                bfs_steps += 1
                bfs_current = node

                if node == goal:
                    bfs_path = path

                for nb in G.neighbors(node):
                    if nb not in bfs_visited:
                        bfs_q.append((nb, path + [nb]))

        # ---------- UCS ----------
        ucs_current = None
        if ucs_pq and ucs_path is None:
            cost, node, path = heapq.heappop(ucs_pq)
            if node not in ucs_visited:
                ucs_visited.add(node)
                ucs_steps += 1
                ucs_current = node

                if node == goal:
                    ucs_path = path
                    ucs_cost = cost

                for nb in G.neighbors(node):
                    if nb not in ucs_visited:
                        heapq.heappush(
                            ucs_pq,
                            (cost + G[node][nb]['weight'],
                             nb,
                             path + [nb])
                        )

        draw(ax1, G, pos, bfs_visited, bfs_current,
             bfs_path, f"BFS – Step {bfs_steps}")

        draw(ax2, G, pos, ucs_visited, ucs_current,
             ucs_path, f"UCS – Step {ucs_steps}")

        plt.pause(1)

        if bfs_path and ucs_path:
            break

    plt.show()

    print("\n=== FINAL RESULTS ===")
    print("BFS Steps:", bfs_steps)
    print("UCS Steps:", ucs_steps)
    print("BFS Path:", bfs_path)
    print("UCS Path:", ucs_path)
    print("UCS Cost:", ucs_cost)

# -----------------------------
# Main
# -----------------------------
if __name__ == "__main__":
    G = create_graph()
    print("Nodes:", list(G.nodes()))

    start = input("Start node: ").strip().upper()
    goal = input("Goal node: ").strip().upper()

    if start not in G or goal not in G:
        print("Invalid node selection.")
    else:
        compare_search(G, start, goal)
