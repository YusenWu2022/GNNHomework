import numpy as np
from myGraph import MyGraph
from memory_profiler import profile

class UllmannSolver(object):
    # basic graphs
    def __init__(self, graph, query):
        self.graph = graph
        self.query = query
        
    # get matrics transpose 
    def m_T(self, graph_vs, query_vs):
        m = np.zeros((len(graph_vs), len(query_vs)))
        for i in graph_vs:
            for j in query_vs:
                if i.label == j.label and len(i.neighbors) <= len(j.neighbors):
                    m[i.index][j.index] = 1
        return m

    # check whether the subgraph(matrics) can be accepted as required subgraph
    def m_accepted(self, m1, m2, m):
        m3 = m.dot(m.dot(m2).T)
        for i in range(m1.shape[0]):
            for j in range(m1.shape[1]):
                if m1[i][j] and not m3[i][j]:
                    return False
        return True

    # refinement for the Ullman algorithm to reduce time
    # following are several places we can do pruning
    def refine(self, graph, query, m):
        m1 = graph.get_mat()
        m2 = query.get_mat()
        for i in range(m.shape[0]):
            for j in range(m.shape[1]):
                if m[i][j]:
                    for k in range(m1.shape[0]):
                        if m1[i][k]:
                            sign = False
                            for l in range(m2.shape[0]):
                                if m[k][l] * m2[l][j]:
                                    sign = True
                                    break
                            if not sign:
                                m[i][j] = 0
                    if not m[i][j]:
                        break
        return m

    # main function
    # @profile
    def solve(self):
        graph_size = len(self.graph.vs)
        query_size = len(self.query.vs)
        m_T = self.m_T(self.graph.vs, self.query.vs)
        # m_T = self.refine(self.graph, self.query, m_T)
        ms = [m_T.copy() for _ in range(graph_size)]  
        
        flag = False
        # early check: if there are one line with sum 0 we can terminate earlier
        for _ in m_T:
            if sum(_) == 0:
                flag = True
                break
        if flag:
            return
        
        # depth in reversion
        depth = 0   
        # current index in cycling
        index = 0   
        # 'H' as reference in paper
        depth_filled = [-1 for _ in range(graph_size + 1)]  
        # 'F' as reference in paper
        column_occupied = [0 for _ in range(query_size + 1)]   

        # initialize settings
        if depth == 0:
            index = depth_filled[0]
        else:
            index = -1
        # total subgraphs fulfilling requirements
        count = 0
        
        # kernel recursion
        while depth >= 0:
            # mark whether current combination is legal
            legal = False
            # go through current possible choices left
            for j in range(index + 1, query_size):
                if m_T[depth][j] == 1 and column_occupied[j] == 0:
                    legal = True
                    column_occupied[j] = 1
                    depth_filled[depth] = j
                    for col in range(query_size):
                        if col != j:
                            m_T[depth][col] = 0
                    # tmp = self.refine(self.graph, self.query, m_T.copy())
                    tmp = m_T.copy()
                    
                    flag = False
                    # early check if illegal terminate earlier
                    for _ in tmp:
                        if sum(_) == 0:
                            flag = True
                            break
                    if flag:
                        legal = False
                        m_T = ms[depth]
                        continue
                    break
            if legal:
                # if legal, go to next depth to do recersion
                depth += 1
                # final level
                if depth == graph_size:
                    if self.m_accepted(self.graph.get_mat(), self.query.get_mat(), m_T.copy()):
                        count += 1
                        # output graphs fulfilling requirements
                        # print(m_T)
                    legal = False
                else:
                    # enter next level for searching 
                    # m_T = self.refine(self.graph, self.query, m_T.copy())
                    ms[depth] = m_T.copy()
                    k = depth_filled[depth]

            if not legal:
                if depth == 0:
                    # print('total: {}'.format(count))
                    return
                # do backtracking
                depth_filled[depth] = -1
                depth -= 1
                m_T = ms[depth].copy()
                index = depth_filled[depth]
                column_occupied[depth_filled[depth]] = 0