from queue import PriorityQueue

coords = {}  # id of node is the key
adjlist = {}  # id of node is the key

with open('E:\\University\\7th Trimester\\AI Lab\\A-1\\input.txt', 'r') as f:
    V = int(f.readline()) # read number of vertices and converts it to an integer.

    for i in range(V): # This loop iterates V times
        strs = f.readline().split() # read a line and split it into a list of strings
        nid, x, y = strs[0], int(strs[1]), int(strs[2])
        coords[nid] = (x, y)  # x, y kept as a tuple
        adjlist[nid] = []  # create an empty list for each node's adjnodes

    E = int(f.readline())
    for i in range(E):
        strs = f.readline().split()
        n1, n2, c = strs[0], strs[1], int(strs[2])
        adjlist[n1].append((n2, c))  # (n2, c) tuple
    startnid = f.readline().rstrip()
    goalnid = f.readline().rstrip()

print('graph')
for nid in adjlist:
    print(nid, coords[nid], '--->', adjlist[nid])
    for tup in adjlist[nid]:
        print('\t', tup[0], tup[1])
print('start', startnid, 'goal', goalnid)


def heuristic(node, goalnid=goalnid):
    x = (coords[goalnid][1] - coords[node][1]) ** 2
    y = (coords[goalnid][0] - coords[node][0]) ** 2
    
    return (y + x) ** 0.5
    
# Class from here 

class State:
    def __init__(self, f, node_id, parent, g):
        self.node_id = node_id
        self.parent = parent
        self.g = g #cumulative
        self.f = f #cumulative + heuristic


def reconstruct_path(node):
    path = []
    while node is not None:
        path.insert(0, node.node_id)
        node = node.parent
    return path

# A* search

q = PriorityQueue()

starting_node_f = 0 + heuristic(startnid) #
starting_node_cost = 0

node = State(starting_node_f, startnid, None, starting_node_cost)
q.put((node.f, node.g, node))

while not q.empty():
    curr = q.get()[2]  
    if curr.node_id == goalnid:
        print(f'Solution Cost: {curr.f}')
        print('Solution Path:', reconstruct_path(curr))
        break
    else:
        for item in adjlist[curr.node_id]:
            g = curr.g + item[1]
            f = g + heuristic(item[0])
            nid = item[0]
            new_node = State(f, nid, curr, g)
            q.put((new_node.f, new_node.g, new_node))

