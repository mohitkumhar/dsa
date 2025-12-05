
class Graph:
    
    def build_graph(self, edges, n):
        graph = []

        for i in range(n):
            graph.append(list())
        
        print(graph)
    
        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])
        
        print(graph)
        return graph


    def bfs(self, edges, n, src):
        graph = self.build_graph(edges, n)

        visited = [False] * n
        queue = []
        bfs_ans = []

        queue.append(src)
        visited[src] = True

        while queue:
            print(queue)
            top_element = queue.pop(0)
            print("top leement", top_element)
            print()
            bfs_ans.append(top_element)

            for element in graph[top_element]:
                print("element", element)
                if not visited[element]:
                    queue.append(element)
                    visited[element] = True

        return bfs_ans 





if __name__ == '__main__':
    edges = [[0,1], [0,2], [1,2], [1,3], [1,4], [2,5], [3,4], [3,5]]
    n = 6
    src = 0

    gr = Graph()
    graph = gr.bfs(edges, n, src)
    print(graph)




