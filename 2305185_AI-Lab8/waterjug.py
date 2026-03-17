import tkinter as tk
from tkinter import messagebox
from collections import deque
import time
import math


class WaterJugGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Water Jug Problem Solver")
        self.root.geometry("1000x750")
        
        self.num_jugs = 2
        self.capacities = []
        self.states = []
        self.target = 0
        
        self.moves = 0
        self.start_time = 0
        self.timer_running = False
        self.ai_solution = []
        self.ai_step = 0
        
        self.setup_initial_config()
        
    def create_overlay(self, parent):
        """Create the watermark overlay - FIXED for tkinter compatibility"""
        overlay_frame = tk.Frame(parent, bg="#2C3E50")  # Solid dark color
        overlay_frame.place(relx=0.5, rely=0.05, anchor="n")
        
        overlay_label = tk.Label(overlay_frame, 
                                text="2305185 [AAYUSH BEURA]", 
                                font=("Segoe UI", 24, "bold"), 
                                fg="#FFD700",  # Gold color
                                bg="#1A252F",  # Darker blue-gray background
                                padx=20, pady=10,
                                bd=3, relief="raised")
        overlay_label.pack()
        
    def setup_initial_config(self):
        self.clear_window()
        self.root.configure(bg="#2C3E50")
        
        frame = tk.Frame(self.root, bg="#34495E", padx=40, pady=40, bd=0)
        frame.place(relx=0.5, rely=0.5, anchor="center")
        
        # Add overlay
        self.create_overlay(self.root)
        
        tk.Label(frame, text="Water Jug Game Config", font=("Segoe UI", 28, "bold"), fg="#ECF0F1", bg="#34495E").pack(pady=(0, 30))
        
        tk.Label(frame, text="Number of Jugs (2 or 3):", font=("Segoe UI", 14), fg="#BDC3C7", bg="#34495E").pack(anchor="w")
        self.entry_num_jugs = tk.Entry(frame, font=("Segoe UI", 14), width=20, bg="#ecf0f1", fg="#2c3e50")
        self.entry_num_jugs.insert(0, "3") # Defaulting to 3 as per the latest request
        self.entry_num_jugs.pack(pady=(5, 25))
        
        tk.Button(frame, text="Next", font=("Segoe UI", 16, "bold"), bg="#27AE60", fg="white", 
                  activebackground="#2ECC71", activeforeground="white", bd=0, padx=20, pady=10, 
                  command=self.setup_input_screen).pack()

    def setup_input_screen(self):
        try:
            self.num_jugs = int(self.entry_num_jugs.get())
            if self.num_jugs not in [2, 3]:
                messagebox.showerror("Invalid Input", "Please enter 2 or 3 jugs.")
                return
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid integer (2 or 3).")
            return
        
        self.clear_window()
        frame = tk.Frame(self.root, bg="#34495E", padx=40, pady=40, bd=0)
        frame.place(relx=0.5, rely=0.5, anchor="center")
        
        # Add overlay
        self.create_overlay(self.root)
        
        tk.Label(frame, text="Enter Capacities", font=("Segoe UI", 28, "bold"), fg="#ECF0F1", bg="#34495E").pack(pady=(0, 20))
        
        self.entries_caps = []
        for i in range(self.num_jugs):
            tk.Label(frame, text=f"Capacity of Jug {i+1}:", font=("Segoe UI", 14), fg="#BDC3C7", bg="#34495E").pack(anchor="w", pady=(10, 0))
            entry = tk.Entry(frame, font=("Segoe UI", 14), width=20, bg="#ecf0f1", fg="#2c3e50")
            entry.pack(pady=(5, 5))
            self.entries_caps.append(entry)
            
        tk.Label(frame, text="Target Volume:", font=("Segoe UI", 14), fg="#BDC3C7", bg="#34495E").pack(anchor="w", pady=(15, 0))
        self.entry_target = tk.Entry(frame, font=("Segoe UI", 14), width=20, bg="#ecf0f1", fg="#2c3e50")
        self.entry_target.pack(pady=(5, 25))
        
        tk.Button(frame, text="Start Game", font=("Segoe UI", 16, "bold"), bg="#27AE60", fg="white", 
                  activebackground="#2ECC71", activeforeground="white", bd=0, padx=20, pady=10, 
                  command=self.start_game).pack()

    def gcd(self, a, b):
        return math.gcd(a, b)

    def find_gcd_list(self, lst):
        res = lst[0]
        for i in range(1, len(lst)):
            res = self.gcd(res, lst[i])
        return res

    def start_game(self):
        try:
            self.capacities = [int(e.get()) for e in self.entries_caps]
            self.target = int(self.entry_target.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid integers.")
            return
        
        for cap in self.capacities:
            if cap <= 0:
                messagebox.showerror("Invalid Input", "Capacities must be > 0.")
                return
        if self.target <= 0:
            messagebox.showerror("Invalid Input", "Target must be > 0.")
            return
        
        if self.target > max(self.capacities):
            messagebox.showerror("Not Feasible", "FURTHER YOU CAN'T PROCEED\nTarget is greater than the max capacity of the given jugs.")
            return
        
        list_gcd = self.find_gcd_list(self.capacities)
        if self.target % list_gcd != 0:
            messagebox.showerror("Not Feasible", "FURTHER YOU CAN'T PROCEED\nTarget cannot be measured with these jugs (GCD rule).")
            return
        
        self.states = [0] * self.num_jugs
        self.moves = 0
        self.start_time = time.time()
        self.timer_running = True
        self.ai_solution = []
        self.ai_step = 0
        
        self.setup_game_screen()
        self.update_timer()
        
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def setup_game_screen(self):
        self.clear_window()
        self.root.configure(bg="#ECF0F1")
        
        # Add overlay FIRST
        self.create_overlay(self.root)
        
        # Top Stats Frame
        top_frame = tk.Frame(self.root, bg="#34495E", pady=15)
        top_frame.pack(side=tk.TOP, fill=tk.X)
        
        self.lbl_moves = tk.Label(top_frame, text="Moves: 0", font=("Segoe UI", 16, "bold"), fg="white", bg="#34495E")
        self.lbl_moves.pack(side=tk.LEFT, padx=50)
        
        self.lbl_time = tk.Label(top_frame, text="Time: 0s", font=("Segoe UI", 16, "bold"), fg="white", bg="#34495E")
        self.lbl_time.pack(side=tk.RIGHT, padx=50)
        
        self.game_frame = tk.Frame(self.root, bg="#ECF0F1")
        self.game_frame.pack(expand=True, fill=tk.BOTH, pady=20)
        
        # Inner frame to hold the jugs horizontally centered
        jugs_container = tk.Frame(self.game_frame, bg="#ECF0F1")
        jugs_container.pack(side=tk.TOP, pady=10)
        
        self.canvases = []
        self.lbl_states = []
        
        for i in range(self.num_jugs):
            j_frame = tk.Frame(jugs_container, bg="#ECF0F1")
            j_frame.pack(side=tk.LEFT, padx=30)
            
            tk.Label(j_frame, text=f"Jug {i+1}", font=("Segoe UI", 18, "bold"), bg="#ECF0F1", fg="#2C3E50").pack()
            canvas = tk.Canvas(j_frame, width=120, height=220, bg="white", bd=0, highlightthickness=4, highlightbackground="#2C3E50")
            canvas.pack(pady=10)
            self.canvases.append(canvas)
            
            lbl = tk.Label(j_frame, text=f"0 / {self.capacities[i]}", font=("Segoe UI", 14, "bold"), bg="#ECF0F1", fg="#2C3E50")
            lbl.pack()
            self.lbl_states.append(lbl)
            
            controls = tk.Frame(j_frame, bg="#ECF0F1")
            controls.pack(pady=10)
            tk.Button(controls, text="Fill", width=8, font=("Segoe UI", 10, "bold"), bg="#3498DB", fg="white", bd=0, pady=5, command=lambda idx=i: self.fill_jug(idx)).pack(side=tk.LEFT, padx=2)
            tk.Button(controls, text="Empty", width=8, font=("Segoe UI", 10, "bold"), bg="#E74C3C", fg="white", bd=0, pady=5, command=lambda idx=i: self.empty_jug(idx)).pack(side=tk.LEFT, padx=2)
        
        # Pour Controls Frame below jugs
        pour_frame = tk.Frame(self.game_frame, bg="#ECF0F1")
        pour_frame.pack(side=tk.TOP, pady=30)
        
        for i in range(self.num_jugs):
            for j in range(self.num_jugs):
                if i != j:
                    btn = tk.Button(pour_frame, text=f"Pour {i+1} ➔ {j+1}", font=("Segoe UI", 11, "bold"), bg="#F39C12", fg="white", bd=0, padx=15, pady=5, command=lambda f=i, t=j: self.pour_jug(f, t))
                    btn.grid(row=i, column=j, padx=10, pady=5)
        
        # Bottom Controls
        bottom_frame = tk.Frame(self.root, bg="#ECF0F1")
        bottom_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=20)
        
        tk.Button(bottom_frame, text="AI Solver (BFS)", font=("Segoe UI", 13, "bold"), bg="#9B59B6", fg="white", bd=0, padx=20, pady=10, command=self.solve_ai).pack(side=tk.LEFT, padx=50)
        
        self.btn_next = tk.Button(bottom_frame, text="Next Step ➔", font=("Segoe UI", 13, "bold"), bg="#1ABC9C", fg="white", bd=0, padx=20, pady=10, command=self.ai_next_step)
        
        tk.Button(bottom_frame, text="Restart Game", font=("Segoe UI", 13, "bold"), bg="#7F8C8D", fg="white", bd=0, padx=20, pady=10, command=self.setup_initial_config).pack(side=tk.RIGHT, padx=50)
        
        self.update_gui()

    def update_timer(self):
        if self.timer_running:
            elapsed = int(time.time() - self.start_time)
            self.lbl_time.config(text=f"Time: {elapsed}s")
            self.root.after(1000, self.update_timer)
            
    def update_gui(self):
        self.lbl_moves.config(text=f"Moves: {self.moves}")
        
        for i in range(self.num_jugs):
            self.lbl_states[i].config(text=f"{self.states[i]} / {self.capacities[i]}")
            self.canvases[i].delete("water")
            if self.states[i] > 0:
                h = (self.states[i] / self.capacities[i]) * 220
                self.canvases[i].create_rectangle(0, 220-h, 120, 220, fill="#3498DB", outline="", tags="water")
                
        if self.target in self.states and self.timer_running:
            self.timer_running = False
            messagebox.showinfo("Congratulations!", f"You solved it in {self.moves} moves!")
            if self.btn_next.winfo_ismapped():
                self.btn_next.pack_forget()

    def fill_jug(self, i):
        if self.states[i] < self.capacities[i]:
            self.states[i] = self.capacities[i]
            self.moves += 1
            self.update_gui()

    def empty_jug(self, i):
        if self.states[i] > 0:
            self.states[i] = 0
            self.moves += 1
            self.update_gui()

    def pour_jug(self, frm, to):
        if self.states[frm] > 0 and self.states[to] < self.capacities[to]:
            amount = min(self.states[frm], self.capacities[to] - self.states[to])
            self.states[frm] -= amount
            self.states[to] += amount
            self.moves += 1
            self.update_gui()

    def bfs_solve(self):
        queue = deque()
        visited = set()
        parent = {}
        
        start_state = tuple([0] * self.num_jugs)
        queue.append(start_state)
        visited.add(start_state)
        parent[start_state] = None
        
        target_state = None
        
        while queue:
            curr = queue.popleft()
            
            if self.target in curr:
                target_state = curr
                break
                
            states = []
            
            # fill
            for i in range(self.num_jugs):
                if curr[i] < self.capacities[i]:
                    ns = list(curr)
                    ns[i] = self.capacities[i]
                    states.append(tuple(ns))
            
            # empty
            for i in range(self.num_jugs):
                if curr[i] > 0:
                    ns = list(curr)
                    ns[i] = 0
                    states.append(tuple(ns))
                    
            # pour
            for i in range(self.num_jugs):
                for j in range(self.num_jugs):
                    if i != j and curr[i] > 0 and curr[j] < self.capacities[j]:
                        ns = list(curr)
                        amount = min(curr[i], self.capacities[j] - curr[j])
                        ns[i] -= amount
                        ns[j] += amount
                        states.append(tuple(ns))
            
            for state in states:
                if state not in visited:
                    visited.add(state)
                    queue.append(state)
                    parent[state] = curr
                    
        if not target_state:
            return []
        
        path = []
        curr = target_state
        while curr is not None:
            path.append(curr)
            curr = parent[curr]
        
        path.reverse()
        return path

    def solve_ai(self):
        sol = self.bfs_solve()
        if not sol:
            messagebox.showinfo("AI Solver", "No solution found!")
            return
        
        self.ai_solution = sol
        self.states = [0] * self.num_jugs
        self.moves = 0
        self.update_gui()
        
        self.ai_step = 1
        self.btn_next.pack(side=tk.LEFT, padx=10)
        
    def ai_next_step(self):
        if self.ai_step < len(self.ai_solution):
            self.states = list(self.ai_solution[self.ai_step])
            self.moves += 1
            self.update_gui()
            self.ai_step += 1
            
        if self.ai_step >= len(self.ai_solution):
            self.btn_next.pack_forget()


if __name__ == "__main__":
    root = tk.Tk()
    app = WaterJugGame(root)
    root.mainloop()
