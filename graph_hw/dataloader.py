from myGraph import MyGraph
from memory_profiler import profile

class GraphQueryLoader(object):
    def __init__(self, filepath):
        graphs = []
        with open(filepath) as f:
            graph = MyGraph()
            # analyse dataset graph and load vertices and edges into graph object
            for line in f.readlines():
                dic = line.strip().split()
                # store current graph; begin a new graph
                if line.startswith('t'):
                    if len(graph.vs) > 0:
                        graphs.append(graph)
                    graph = MyGraph()
                # load vertice
                elif line.startswith('v'):
                    graph.add_v(*dic[1:])
                # load edge
                elif line.startswith('e'):
                    graph.add_e(*dic[1:])
        self.graphs = graphs
        
    def get_graphs(self):
        return self.graphs
