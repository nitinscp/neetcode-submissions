class Solution:
    def findCheapestPrice(self, num_cities: int, all_flights: List[List[int]], source_city: int, destination_city: int, max_stops: int) -> int:
        # Create a graph representation from the list of flights for efficient lookups.
        # The graph maps a city to a list of its outgoing flights (destination_city, price).
        graph = defaultdict(list)
        for from_city, to_city, flight_price in all_flights:
            graph[from_city].append((to_city, flight_price))

        distance = [float('inf')]*num_cities

        queue = deque([(0,0,source_city)])
        distance[source_city] = 0

        while queue :
            stops_made, distance_till_current_city, current_city = queue.popleft()

            if stops_made > max_stops:
                continue
            
            

            for neighbor_city, flight_cost in graph[current_city]:
                
                if stops_made <= max_stops and distance[neighbor_city] > flight_cost + distance_till_current_city:
                    distance[neighbor_city] = flight_cost + distance_till_current_city
                    queue.append((stops_made+1,distance[neighbor_city],neighbor_city))

        if distance[destination_city] == float('inf'):
            return -1
        else :
            return distance[destination_city]
        return -1


        