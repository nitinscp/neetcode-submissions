class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        total_courses = numCourses
        if prerequisites == None or len(prerequisites) == 0:
            return True
        
        graph = defaultdict(list)
        in_degree = defaultdict(int)

        for course, pre_course in prerequisites:
            graph[pre_course].append(course)
            in_degree[course] += 1
        
        queue = deque()

        for course in range(numCourses):
            if in_degree[course] == 0:
                queue.append(course)
        
        while queue:

            current_course = queue.popleft()
            total_courses -=1
            if total_courses == 0:
                return True

            for neighbour in graph[current_course]:
                in_degree[neighbour] -= 1
                if in_degree[neighbour] == 0:
                    queue.append(neighbour)

        return total_courses == 0

        

        
        

        


        