from tqdm import tqdm
from dataloader import GraphQueryLoader
from Ullmann_Isomorphism import UllmannSolver


if __name__ == '__main__':
    # read graphs and subgraphs
    graph_set = ["mygraphdb.data"]
    query_set = ["Q4.my","Q8.my","Q12.my","Q16.my","Q20.my","Q24.my"]
    graph_id = 0
    query_id = 0
    graphs = GraphQueryLoader('./graphDB/graphDB/'+graph_set[graph_id]).get_graphs()
    queries = GraphQueryLoader('./graphDB/graphDB/'+query_set[query_id]).get_graphs()

    print("Original graphs count: "+str(len(graphs)))
    print("Original queries count: "+str(len(queries)))
    print("-----------------------------------begin solving----------------------------------")
    for i in tqdm(graphs):
        for j in queries:
            # run ullmann isomorphism search
            solver = UllmannSolver(i, j)
            solver.solve()
    print("-----------------------------------solving ends------------------------------------")

