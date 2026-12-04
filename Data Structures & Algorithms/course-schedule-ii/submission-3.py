class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        vertices = [i for i in range(numCourses)]
        out_edges = [[] for v in vertices]
        in_degree = [0] * numCourses
        for prereq in prerequisites:
            out_edges[prereq[1]].append(prereq[0])
            in_degree[prereq[0]] += 1
        

        queue = deque()
        for v in vertices:
            if in_degree[v] == 0:
                queue.append(v)
        
        # Roots of all DAG connected components have degree zero
        # If no root was found, there must be a cycle
        # if not queue:
        #     return []
        
        # print(queue)
        
        visited = set()
        order = []
        while queue:
            v = queue.popleft()
            if v not in visited:
                # print(v)
                order.append(v)
                visited.add(v)
            for w in out_edges[v]:
                in_degree[w] -= 1
                if in_degree[w] == 0:
                    if w in visited:
                        return []
                    queue.append(w)
        
        if len(visited) < numCourses:
            return []

        return order

