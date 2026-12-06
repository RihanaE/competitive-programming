class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda interval: interval[1])

        previous_end = float("-inf")
        removed = 0

        for start, end in intervals:
            if start < previous_end:
                removed += 1
            else:
                previous_end = end

        return removed