class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        output = [0 for i in range(len(temperatures))]
        for i in range(len(temperatures)):
            while len(stack) > 0 and temperatures[i] > temperatures[stack[-1]]:
                prev_temp_index = stack.pop()
                output[prev_temp_index] = i - prev_temp_index

            stack.append(i)

        return output
        
        