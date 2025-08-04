### Main modules
In myGraph.py:
    class V, E, MyGraph
In Ullmann_Isomorphism.py:
    class UllmannSolver
In dataloader.py:
    class GraphQueryLoader(object)
In run_exp.py
    main entrance for execution

### User guidance 
First we go to run_exp.py. And then we change graph_id and query_id to choose which file Ullman read graph data from.
Then we initialize UllmannSolver module to do Ullmann Isomorphism searching based on original paper.
We also implement basic refinement method for the algorithm.

# Time and Space analysis
Theoretically in terms of time complexity, Ullmann's algorithm in its basic form can have an exponential time complexity due to the exhaustive search it performs. The algorithm explores all possible mappings between the vertices of the query graph and the data graph, and for each partial mapping, it tries to extend it to a complete mapping; Regarding space complexity, Ullmann's algorithm requires space proportional to the number of vertices in the graphs, as it needs to store the current state of the mapping and the intermediate results. So formally we can say it's O(|V||E|). The space complexity is also affected by the use of data structures to keep track of the explored and unexplored vertices and edges. The algorithm may also require additional space for storing auxiliary information used in the refinement process, which helps to prune the search space

Experimentally, in different subgraph set("Q4.my","Q8.my","Q12.my","Q16.my","Q20.my","Q24.my") the time cost are significantly differnt. As an example for Q4.my it takes 5m36s to finish all 10000*1000 mapping queries for the limited efficiency of python code exacution. And with further refinement we reduce the time by about 19%; For space consumption, our observation is ~190.4M for Q4.my, 192.8M for Q8.my and 195.8M for Q12.my with memory_profiler module and the trend basically follows theory estimation.

