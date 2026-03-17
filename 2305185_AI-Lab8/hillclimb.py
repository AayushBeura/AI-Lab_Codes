import tkinter as tk
from tkinter import simpledialog, messagebox
import networkx as nx
import matplotlib.pyplot as plt
import math
print("Roll Number: 2305185 [Aayush Beura]")

class GraphBuilder:
    def __init__(self):
        self.num_nodes = 0
        self.edges = {} # (u, v): weight
        self.start_node = None
        self.goal_node = None
        self.get_num_nodes()
        
    def get_num_nodes(self):
        root = tk.Tk()
        root.title("Number of Nodes")
        root.geometry("350x200")
        root.configure(bg="#2C3E50")
        
        tk.Label(root, text="Hill Climbing Terrain Builder", font=("Segoe UI", 16, "bold"), bg="#2C3E50", fg="white").pack(pady=10)
        tk.Label(root, text="Enter number of nodes:", font=("Segoe UI", 12), bg="#2C3E50", fg="white").pack(pady=5)
        
        entry = tk.Entry(root, font=("Segoe UI", 14))
        entry.pack(pady=5)
        
        def submit():
            try:
                self.num_nodes = int(entry.get())
                if self.num_nodes < 2:
                    messagebox.showerror("Error", "Please enter at least 2 nodes")
                    return
                root.destroy()
                self.build_graph()
            except ValueError:
                messagebox.showerror("Error", "Valid integer please")
                
        tk.Button(root, text="Start Building", font=("Segoe UI", 12, "bold"), bg="#27AE60", fg="white", bd=0, command=submit).pack(pady=15)
        root.mainloop()

    def build_graph(self):
        self.root = tk.Tk()
        self.root.title("Build Graph Terrain")
        self.root.geometry("800x700")
        self.root.configure(bg="#ECF0F1")
        
        tk.Label(self.root, text="Click a node, then click another to add/update an edge weight. [2305185 - AAYUSH BEURA]", font=("Segoe UI", 14), bg="#ECF0F1").pack(pady=10)
        tk.Label(self.root, text="Node Value (Height) = Max incident edge weight. Move depends *only* on the next edge weight!", font=("Segoe UI", 12, "italic"), fg="#7F8C8D", bg="#ECF0F1").pack()
        
        self.canvas = tk.Canvas(self.root, width=600, height=500, bg="white", highlightthickness=2, highlightbackground="#BDC3C7")
        self.canvas.pack(pady=10)
        
        self.node_positions = {}
        cx, cy = 300, 250
        r = 200
        for i in range(self.num_nodes):
            angle = i * (2 * math.pi / self.num_nodes) - math.pi/2 # Start from top
            x = cx + r * math.cos(angle)
            y = cy + r * math.sin(angle)
            self.node_positions[i] = (x, y)
            
        self.selected_node = None
        self.canvas.bind("<Button-1>", self.on_click)
        
        start_frame = tk.Frame(self.root, bg="#ECF0F1")
        start_frame.pack()
        tk.Label(start_frame, text="Start node for Hill Climbing:", font=("Segoe UI", 12), bg="#ECF0F1").pack(side=tk.LEFT, padx=5)
        self.start_entry = tk.Entry(start_frame, width=5, font=("Segoe UI", 12))
        self.start_entry.insert(0, "0")
        self.start_entry.pack(side=tk.LEFT)
        
        tk.Label(start_frame, text="Goal node (optional):", font=("Segoe UI", 12), bg="#ECF0F1").pack(side=tk.LEFT, padx=(15, 5))
        self.goal_entry = tk.Entry(start_frame, width=5, font=("Segoe UI", 12))
        self.goal_entry.pack(side=tk.LEFT)
        
        tk.Button(self.root, text="Proceed ➔", command=self.proceed, font=("Segoe UI", 14, "bold"), bg="#2980B9", fg="white", bd=0, padx=20, pady=5).pack(pady=15)
        
        self.draw_all()
        self.root.mainloop()

    def draw_all(self):
        self.canvas.delete("all")
        
        # Draw edges
        for (u, v), w in self.edges.items():
            x1, y1 = self.node_positions[u]
            x2, y2 = self.node_positions[v]
            self.canvas.create_line(x1, y1, x2, y2, fill="#34495E", width=2)
            
            # Draw weight
            mx, my = (x1+x2)/2, (y1+y2)/2
            self.canvas.create_oval(mx-12, my-12, mx+12, my+12, fill="#F1C40F", outline="")
            self.canvas.create_text(mx, my, text=str(w), fill="#2C3E50", font=("Segoe UI", 10, "bold"))
            
        # Draw nodes
        for i, (x, y) in self.node_positions.items():
            color = "#E74C3C" if i == self.selected_node else "#3498DB"
            self.canvas.create_oval(x-20, y-20, x+20, y+20, fill=color, outline="#2980B9", width=2)
            self.canvas.create_text(x, y, text=str(i), fill="white", font=("Segoe UI", 12, "bold"))

    def on_click(self, event):
        clicked = None
        for i, (x, y) in self.node_positions.items():
            if (event.x - x)**2 + (event.y - y)**2 <= 600:
                clicked = i
                break
                
        if clicked is not None:
            if self.selected_node is None:
                self.selected_node = clicked
            elif self.selected_node == clicked:
                self.selected_node = None # Deselect
            else:
                w = simpledialog.askinteger("Weight", f"Enter weight for edge {self.selected_node}-{clicked}:", parent=self.root)
                if w is not None:
                    u, v = min(self.selected_node, clicked), max(self.selected_node, clicked)
                    self.edges[(u, v)] = w
                self.selected_node = None
            self.draw_all()

    def proceed(self):
        try:
            val = int(self.start_entry.get())
            if val < 0 or val >= self.num_nodes:
                messagebox.showerror("Error", f"Start node must be between 0 and {self.num_nodes-1}")
                return
            self.start_node = val
            
            goal_val_str = self.goal_entry.get().strip()
            if goal_val_str:
                goal_val = int(goal_val_str)
                if goal_val < 0 or goal_val >= self.num_nodes:
                    messagebox.showerror("Error", f"Goal node must be between 0 and {self.num_nodes-1}")
                    return
                self.goal_node = goal_val
            else:
                self.goal_node = -1
        except ValueError:
            messagebox.showerror("Error", "Valid integer please for start/goal node")
            return
            
        self.root.destroy()


if __name__ == "__main__":
    builder = GraphBuilder()
    if builder.num_nodes < 2 or builder.start_node is None:
        exit()
        
    # Build NetworkX Graph
    G = nx.Graph()
    G.add_nodes_from(range(builder.num_nodes))
    for (u, v), w in builder.edges.items():
        G.add_edge(u, v, weight=w)
        
    # Define node values (height is their maximum incident edge weight)
    node_values = {}
    for n in G.nodes():
        node_values[n] = max([data['weight'] for _, _, data in G.edges(n, data=True)]) if G.edges(n) else 0
        
    global_max_node = max(node_values, key=node_values.get) if node_values else 0
    global_max_val = node_values[global_max_node] if node_values else 0
    
    # Run Hill Climbing
    curr = builder.start_node
    path = [curr]
    visited = {curr}
    current_height = 0  # Starting height is 0
    
    while True:
        if curr == builder.goal_node:
            break
            
        neighbors = [n for n in G.neighbors(curr) if n not in visited]
        if not neighbors:
            break
            
        # Explore purely by the immediate edge weights (as asked)
        best_neighbor = None
        best_weight = -float('inf')
        
        for nb in neighbors:
            w = G[curr][nb]['weight']
            if w > best_weight:
                best_weight = w
                best_neighbor = nb
                
        # Move condition: strictly climbing towards a higher edge weight
        if best_weight > current_height:
            current_height = best_weight
            curr = best_neighbor
            visited.add(curr)
            path.append(curr)
        else:
            # Stuck in local maximum
            break
            
    final_node = path[-1]
    is_global_max = (current_height == global_max_val)
    reached_goal = (final_node == builder.goal_node)
    
    # Visualizing Animation
    plt.ion()
    fig = plt.figure(figsize=(14, 6))
    fig.canvas.manager.set_window_title('Hill Climbing Visualization')
    fig.suptitle("Hill Climbing Search Simulation - 2305185 [Aayush Beura]",
             fontsize=18, fontweight='bold', y=0.98)
    
    ax1 = fig.add_subplot(121)
    ax2 = fig.add_subplot(122)
    
    # Use circular layout for matching the UI layout
    pos = nx.circular_layout(G)
    
    # Animate Path Steps
    for i, step_node in enumerate(path):
        ax1.clear()
        ax1.set_title(f"Hill Climbing Step {i+1} / {len(path)}\nCurrent Node: {step_node} (Value: {node_values.get(step_node, 0)})", fontsize=14)
        
        # Base Graph
        nx.draw(G, pos, ax=ax1, with_labels=True, node_color='lightgray', node_size=600, font_weight='bold')
        edge_labels = nx.get_edge_attributes(G, 'weight')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax1, font_color='blue')
        
        # Highlight Traversed Edge paths
        if len(path[:i+1]) > 1:
            path_edges = list(zip(path[:i], path[1:i+1]))
            nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=3, ax=ax1)
            
        # Highlight Curr Node
        nx.draw_networkx_nodes(G, pos, nodelist=[step_node], node_color='red', node_size=800, ax=ax1)
        
        plt.draw()
        plt.pause(2.0)
        
    plt.ioff()
    
    # Display Resulting Bar Chart
    ax2.clear()
    nodes = list(G.nodes())
    values = [node_values[n] for n in nodes]
    
    colors = []
    for n in nodes:
        if n == builder.goal_node and reached_goal:
            colors.append('plum')
        elif n == global_max_node:
            colors.append('lightgreen')
        elif n == final_node and not reached_goal and not is_global_max:
            colors.append('salmon')
        else:
            colors.append('skyblue')
            
    bars = ax2.bar(nodes, values, color=colors)
    ax2.set_xlabel("Nodes", fontsize=12)
    ax2.set_ylabel("Node Value (Height = Max Incident Edge Weight)", fontsize=12)
    
    if reached_goal:
        title_text = f"Goal State Reached! (Node {builder.goal_node})"
        title_color = 'purple'
    elif is_global_max:
        title_text = "Global Maximum Reached!"
        title_color = 'green'
    else:
        title_text = f"Stuck in Local Maximum (Node {final_node})!"
        title_color = 'red'
        
    ax2.set_title(title_text, fontweight='bold', fontsize=14, color=title_color)
    
    from matplotlib.patches import Patch
    legend_elements = [Patch(facecolor='skyblue', label='Other Nodes')]
    
    if reached_goal:
        legend_elements.append(Patch(facecolor='plum', label='Goal Reached'))
    if is_global_max:
        legend_elements.append(Patch(facecolor='lightgreen', label='Global Max'))
    if not is_global_max and not reached_goal:
        legend_elements.append(Patch(facecolor='salmon', label='Local Max (Stuck)'))
        
    ax2.legend(handles=legend_elements)
    ax2.set_xticks(nodes)
    
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.show()
