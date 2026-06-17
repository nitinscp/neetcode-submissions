class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        # recurrence relation
        # min_cost_to_reach[i] = (min_cost_to_reach[i-1] + cost[i-1] , min_cost[i-2] + cost[i-2])

        # min_cost_to_reach[1]=0
        # min_cost_to_Reach[2] = 0
        total_steps = len(cost)
        min_cost_to_reach = [0] * (total_steps+1)

        for index in range(2, total_steps+1):
            min_cost_to_reach[index] = min(min_cost_to_reach[index-1]+ cost[index-1], min_cost_to_reach[index-2] + cost[index-2])

        return   min_cost_to_reach[total_steps]
        