import heapq
import random
import matplotlib.pyplot as plt
import networkx as nx



# 1. Create the 5x4 grid
G = nx.grid_2d_graph(5, 4)
start_node = (0, 0)
end_node = (3, 3)

# 2. Assign random integer weights to every edge
for u, v in G.edges():
    G[u][v]["weight"] = random.randint(1, 5)

# --- Visualization Context ---
pos = {node: node for node in G.nodes()}

# Generate node color array
node_colors = []
for node in G.nodes():
    if node == start_node or node == end_node:
        node_colors.append("red")
    else:
        node_colors.append("blue")

# Create edge labels matching random weights

# Generate edge coloring to highlight the final path explicitly
edge_labels = {(u, v): G[u][v]["weight"] for u, v in G.edges()}
edge_colors = []
for u, v in G.edges():
    edge_colors.append("gray")

plt.figure(figsize=(8, 8))

# Draw everything
nx.draw_networkx_nodes(
    G, pos, node_color=node_colors, node_size=600, label="Nodes"
)
nx.draw_networkx_edges(G, pos, edge_color=edge_colors, width=2)
nx.draw_networkx_labels(G, pos, font_size=8, font_color="white")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10)


plt.show()