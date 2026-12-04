class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        vertices = [i for i in range(numCourses)]
        out_edges = [set() for v in vertices]
        in_degree = [0] * numCourses
        prereqs = [set() for v in vertices]
        for prereq in prerequisites:
            out_edges[prereq[0]].add(prereq[1])
            in_degree[prereq[1]] += 1

        queue = deque()
        for v in vertices:
            if in_degree[v] == 0:
                queue.append(v)
        
        # print(queue)
        
        order = []
        num_processed = 0
        while queue:
            v = queue.popleft()
            num_processed += 1
            # print(v)
            order.append(v)
            for w in out_edges[v]:
                prereqs[w].update(prereqs[v])
                prereqs[w].add(v)
                in_degree[w] -= 1
                if in_degree[w] == 0:
                    queue.append(w)
        
        return [u in prereqs[v] for u,v in queries]