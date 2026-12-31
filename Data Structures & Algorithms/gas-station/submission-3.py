class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        
        total_balance = 0
        remaining_gas = 0
        start_index = 0
        for i in range(len(gas)):
            remaining_gas = remaining_gas + gas[i] - cost[i]
            total_balance = total_balance + gas[i] - cost[i]

            if remaining_gas < 0:
                start_index = i + 1
                remaining_gas = 0 
        
        return start_index if total_balance >= 0 else -1
                

