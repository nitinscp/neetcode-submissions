class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)

        for u, v, time in times:
            graph[u].append((v, time))
	
        distances = {node: float('inf') for node in range(1,n+1) }

        distances[k] = 0

        priority_queue = [(0, k)]

        while priority_queue:
            current_distance, current_node = heapq.heappop(priority_queue)

            if current_distance > distances[current_node]:
                continue


            #explore neighbour nodes
            for neighbor, time in graph[current_node]:
                
                distance = current_distance + time
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(priority_queue, (distances[neighbor], neighbor))
        max_distance_value = max(distances.values())

        return max_distance_value if max_distance_value != float('inf') else  -1