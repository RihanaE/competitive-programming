class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numbers = set(nums)
        longest = 0

        for num in numbers:
            # Only start from the smallest number in a sequence.
            if num - 1 not in numbers:
                current = num

                while current + 1 in numbers:
                    current += 1

                longest = max(longest, current - num + 1)

        return longest