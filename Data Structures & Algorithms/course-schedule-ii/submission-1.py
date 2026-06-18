class Solution:
    def findOrder(self, total_courses: int, prerequisites: list[list[int]]) -> list[int]:

        graph = defaultdict(list)

        indegree = [0]*total_courses

        for course, pre_course in prerequisites:
            graph[pre_course].append(course)
            indegree[course] += 1

        queue = deque()

        for course in range(total_courses):
            if indegree[course] == 0:
                queue.append(course)

        course_taken = []

        while queue:
            course = queue.popleft()

            course_taken.append(course)

            for next_course in graph[course]:
                indegree[next_course] -= 1
                if indegree[next_course] == 0:
                    queue.append(next_course)

        return course_taken if len(course_taken) == total_courses else []     