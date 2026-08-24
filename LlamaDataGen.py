import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import random
from collections import Counter


# G_fb = nx.krackhardt_kite_graph()
# G_fb=nx.star_graph(50)
# G_fb = nx.karate_club_graph()
# G_fb=nx.balanced_tree(2,5)
# G_fb = nx.read_edgelist("C:/Users/e17/Desktop/data/facebook_combined.txt", create_using = nx.Graph(), nodetype = int)
# G_fb = nx.read_edgelist("C:/Users/e17/Desktop/27.txt", create_using = nx.Graph(), nodetype = int)
# G_fb = nx.read_graphml('C:/Users/e17/Desktop/Networkdata/test.graphml')
G_fb = nx.random_geometric_graph(300, 0.150)

"""#Aeryn long network
G_fb=nx.Graph()
H=nx.path_graph(27)
G_fb.add_nodes_from(H)
G_fb.add_edge(1,10)
G_fb.add_edge(2,3)
G_fb.add_edge(5,8)
G_fb.add_edge(5,4)
G_fb.add_edge(3,4)
G_fb.add_edge(2,5)
G_fb.add_edge(1,9)
G_fb.add_edge(6,7)
G_fb.add_edge(7,4)
G_fb.add_edge(6,9)
G_fb.add_edge(8,7)
G_fb.add_edge(0,2)
G_fb.add_edge(9,4)
G_fb.add_edge(10,11)
G_fb.add_edge(3,11)
G_fb.add_edge(9,11)
G_fb.add_edge(8,12)
G_fb.add_edge(12,13)
G_fb.add_edge(7,13)
G_fb.add_edge(0,21)
G_fb.add_edge(21,5)
G_fb.add_edge(19,6)
G_fb.add_edge(19,13)
G_fb.add_edge(12,18)
G_fb.add_edge(18,16)
G_fb.add_edge(13,16)
G_fb.add_edge(16,15)
G_fb.add_edge(19,15)
G_fb.add_edge(1,14)
G_fb.add_edge(15,17)
G_fb.add_edge(1,14)
G_fb.add_edge(6,14)
G_fb.add_edge(25,14)
G_fb.add_edge(25,19)
G_fb.add_edge(17,25)
G_fb.add_edge(21,22)
G_fb.add_edge(8,22)
G_fb.add_edge(12,26)
G_fb.add_edge(22,26)
G_fb.add_edge(20,18)
G_fb.add_edge(20,26)
G_fb.add_edge(24,0)
G_fb.add_edge(23,10)"""


# Aeryn random geometric orientation
"""G_fb=nx.Graph()
H=nx.path_graph(30)
G_fb.add_nodes_from(H)
G_fb.add_edge(1,2)
G_fb.add_edge(7,11)
G_fb.add_edge(8,30)
G_fb.add_edge(27,15)
G_fb.add_edge(27,26)
G_fb.add_edge(13,4)
G_fb.add_edge(22,1)
G_fb.add_edge(23,7)
G_fb.add_edge(20,6)
G_fb.add_edge(24,1)
G_fb.add_edge(20,17)
G_fb.add_edge(25,29)
G_fb.add_edge(25,7)
G_fb.add_edge(13,7)
G_fb.add_edge(25,28)
G_fb.add_edge(28,26)
G_fb.add_edge(26,15)
G_fb.add_edge(15,12)
G_fb.add_edge(28,16)
G_fb.add_edge(26,16)
G_fb.add_edge(15,16)
G_fb.add_edge(29,7)
G_fb.add_edge(3,11)
G_fb.add_edge(3,10)
G_fb.add_edge(12,30)
G_fb.add_edge(12,17)
G_fb.add_edge(16,20)
G_fb.add_edge(16,7)
G_fb.add_edge(1,11)
G_fb.add_edge(20,24)
G_fb.add_edge(1,8)
G_fb.add_edge(1,5)
G_fb.add_edge(1,7)
G_fb.add_edge(2,3)
G_fb.add_edge(2,5)
G_fb.add_edge(2,9)
G_fb.add_edge(7,18)
G_fb.add_edge(3,9)
G_fb.add_edge(2,9)
G_fb.add_edge(4,6)
G_fb.add_edge(1,0)
G_fb.add_edge(6,2)
G_fb.add_edge(1,6)
G_fb.add_edge(2,12)
G_fb.add_edge(1,9)
G_fb.add_edge(3,19)
G_fb.add_edge(1,14)
G_fb.add_edge(1,30)
G_fb.add_edge(2,30)
G_fb.add_edge(3,21)
G_fb.add_edge(0,7)"""


# Miami road network
"""G_fb=nx.Graph()
H=nx.path_graph(12)
G_fb.add_nodes_from(H)
G_fb.add_edge(1,10)
#G_fb.add_edge(4,5)
G_fb.add_edge(2,3)
G_fb.add_edge(3,4)
G_fb.add_edge(1,3)
G_fb.add_edge(2,5)
G_fb.add_edge(0,1)
G_fb.add_edge(6,7)
G_fb.add_edge(7,4)
G_fb.add_edge(6,9)
G_fb.add_edge(8,5)
G_fb.add_edge(0,2)
G_fb.add_edge(8,7)
G_fb.add_edge(9,4)
G_fb.add_edge(10,11)
G_fb.add_edge(3,11)
G_fb.add_edge(9,11)"""


# Create network layout for visualizations
spring_pos = nx.spring_layout(G_fb)
plt.axis("off")
nx.draw_networkx(G_fb, pos = spring_pos, with_labels = False, node_size = 35)
plt.figure(figsize=(8, 8))
nx.draw(G_fb, pos=spring_pos, with_labels=False, node_size=70)
plt.show()


# establish iterations of while loop (loops) and random walk count (counter)
counter = 0
loops = 1


mylist = []
# run while loop for multiple attempts at random walker
while loops <= 10000:

    rc = random.choice(list(G_fb.nodes()))
    VisitedVertex = {}

    # Execute random walk
    while counter <= 78:
        if rc in VisitedVertex:
            VisitedVertex[rc] += 1
        else:
            VisitedVertex[rc] = 1

        Vertex_Neighbors = list(G_fb.neighbors(rc))
        rc = random.choice(Vertex_Neighbors)
        counter += 1

    # Organize the vertex list in most visited decrescent order
    mostvisited = sorted(VisitedVertex, key=VisitedVertex.get, reverse=True)
    # Separate the top 30 most visited vertex
    top_top = mostvisited[:200]
    # print(top_top)
    # create a list of most visited sites for plotting for each iteration
    mylist.append(top_top)

    loops = loops + 1
    counter = 0
print("all done!")


# list operations to clean up data for plotting
flat = []
for i in mylist:
    for j in i:
        flat.append(j)

Count = Counter(flat)


vals = Count.values()
values = list(vals)
keys = Count.keys()
labels = list(keys)

Norm_Vals = [float(i) / max(values) for i in values]
Norm_Values = sorted(Norm_Vals, reverse=True)

# print(vals)
# print(keys)
# For geodesic graph
# pos = nx.get_node_attributes(G_fb, 'pos')
pos = nx.get_node_attributes(G_fb, "pos")


# find node near center (0.5,0.5)
dmin = 1
ncenter = 0
for n in pos:
    x, y = pos[n]
    d = (x - 0.5) ** 2 + (y - 0.5) ** 2
    if d < dmin:
        ncenter = n
        dmin = d

# color by path length from node near center
p = dict(nx.single_source_shortest_path_length(G_fb, ncenter))

"""plt.figure(figsize=(10, 10))"""
nx.draw_networkx_edges(G_fb, spring_pos, nodelist=[ncenter], alpha=0.99)
nx.draw_networkx_nodes(G_fb, spring_pos, nodelist=list(p.keys()),
                       node_size=70,
                       node_color=list(p.values()),
                       cmap=plt.cm.Reds_r)

plt.xlim(-0.05, 1.05)
plt.ylim(-0.05, 1.05)
plt.axis('off')
plt.show()


ppp = dict(nx.single_source_shortest_path_length(G_fb, ncenter))

labels2 = [float(i) for i in labels]
labels3 = ["{:.0f}".format(x) for x in labels2]

# Random Walk Frequency Mapped to Network
plt.figure(figsize=(10, 10))
nx.draw_networkx_edges(G_fb, spring_pos, alpha=0.5)
nx.draw_networkx_nodes(
    G_fb, spring_pos, nodelist=labels, node_size=70, node_color=values, cmap=plt.cm.cool
)
# plt.xlim(-0.05, 1.05)
# plt.ylim(-0.05, 1.05)
plt.axis("off")
plt.show()

plt.figure(figsize=(5, 5))
plt.plot(Norm_Values)
plt.ylabel("Ranking (Normalized)")
plt.legend(["RW Frequency"], loc=0)
plt.show()

"""#Barplot stuff"""
plt.figure(figsize=(12, 5))
plt.bar(labels, values, align='center', alpha=1.0, color='blue')
plt.xlabel("Node")
plt.ylabel("Visitation frequency")
plt.title("Random walk over Network-G")

plt.show()

centrality = nx.eigenvector_centrality(G_fb)
# print(["%s %0.2f" % (node, centrality[node]) for node in centrality])


"""#Eigenvector Centrality Mapped to Network"""
dd=dict(nx.eigenvector_centrality(G_fb))
plt.figure(figsize=(10, 10))
nx.draw_networkx_edges(G_fb, spring_pos, nodelist=[ncenter], alpha=0.5)
nx.draw_networkx_nodes(G_fb, spring_pos, nodelist=list(dd.keys()),
                       node_size=70,
                       node_color=list(dd.values()),
                       cmap=plt.cm.cool)
plt.xlim(-0.05, 1.05)
plt.ylim(-0.05, 1.05)
plt.axis('off')

EigCen = sorted(dd.values(), reverse=True)
Norm_EigCen = [float(i) / max(EigCen) for i in EigCen]


"""#Degree Centrality mapped to Network"""
dc = dict(nx.degree(G_fb))
plt.figure(figsize=(10, 10))
nx.draw_networkx_edges(G_fb, spring_pos, nodelist=[ncenter], alpha=0.5)
nx.draw_networkx_nodes(
    G_fb,
    spring_pos,
    nodelist=list(dc.keys()),
    node_size=70,
    node_color=list(dc.values()),
    cmap=plt.cm.cool,
)
plt.xlim(-0.05, 1.05)
plt.ylim(-0.05, 1.05)
plt.axis("off")

degree_sequence = sorted(dc.values(), reverse=True)
Norm_DS = [float(i) / max(degree_sequence) for i in degree_sequence]

C = [a - b for a, b in zip(Norm_Values, Norm_DS)]
# SquareC = list(np.array(C)**2)
# SumC = sum(SquareC)
# RSE = math.sqrt(SumC)


def rmse(predictions, targets):
    return np.sqrt(((predictions - targets) ** 2).mean())


rmse_val = rmse(np.array(Norm_Values), np.array(Norm_DS))

plt.figure(figsize=(7, 7))
plt.plot(Norm_DS)
plt.plot(Norm_Values)
plt.plot(Norm_EigCen)
plt.plot(C)
plt.xlabel("Node")
plt.ylabel("Ranking (Normalized)")
plt.legend(
    [
        "Degree Frequency",
        "RW Frequency",
        "Eigenvector Centrality",
        "Residuals: Degree - RW",
    ],
    loc=0,
)
plt.show()

print("rms error is: " + str(rmse_val))


# Barplot stuff
plt.figure(figsize=(15, 5))
plt.bar(labels, values, align="center", alpha=1.0, color="blue")
plt.xlabel("Node")
plt.ylabel("Visitation frequency")
plt.title("Random walk over Network-G")

plt.show()
