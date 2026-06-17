class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        order = []
        graph = defaultdict(list)
        in_degree = defaultdict(int)

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            in_degree[course]+= 1
        

        queue = deque()
        for course_id in range(numCourses):
            if in_degree[course_id] == 0:
                queue.append(course_id)
        
        while queue:
            current_course = queue.popleft()
            order.append(current_course)
            for dependent_course in graph[current_course]:

                in_degree[dependent_course] -= 1
                if in_degree[dependent_course] == 0:
                    queue.append(dependent_course)

        if len(order) != numCourses:
            return []
        else:
            return order 
        