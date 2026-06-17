class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        indegree = defaultdict(int)
        for u, v in prerequisites:
            graph[v].append(u)
            indegree[u] = indegree[u] + 1
        queue = deque()
        for course_id in range(numCourses):
            if indegree[course_id] == 0:
                queue.append(course_id)
        num_courses_extracted = 0
        while queue:
            current_course = queue.pop()
            num_courses_extracted += 1
            for dependent_course in graph[current_course]:
                indegree[dependent_course] -= 1
                if indegree[dependent_course] == 0:
                    queue.append(dependent_course)
        return num_courses_extracted == numCourses

        