class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], x[1]))
        
        prev_end = intervals[0][1]

        removals = 0

        for i in range(1, len(intervals)):
            if prev_end > intervals[i][0]:
                removals += 1
                prev_end = min(intervals[i][1], prev_end)
            
            else:
                prev_end = intervals[i][1]

        return removals
                