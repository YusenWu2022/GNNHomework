import numpy as np


# vertice class
class V(object):
    def __init__(self, index, label):
        self.index = index
        self.label = label
        self.neighbors = []


# edge class
class E(object):

    def __init__(self, _from, to, label):
        self._from = _from
        self.to = to
        self.label = label

# graph class
class MyGraph(object):

    def __init__(self):
        self.vs = []
        self.es = []
        self.mat = None

    # add vertices
    def add_v(self, index, label):
        self.vs.append(V(int(index), label))

    # add edges
    def add_e(self, _from, to, label):
        _from = int(_from)
        to = int(to)
        new_e = E(_from, to, label)
        new_e_T = E(to, _from, label)
        self.es.append(new_e)
        self.vs[_from].neighbors.append(self.vs[to])
        self.es.append(new_e_T)
        self.vs[to].neighbors.append(self.vs[_from])

    # return graph with the format of matrics
    def get_mat(self):
        if self.mat is None:
            self.mat = np.zeros((len(self.vs), len(self.vs)))
            for v_from in self.vs:
                for v_to in v_from.neighbors:
                    self.mat[v_from.index][v_to.index] = 1
        return self.mat
