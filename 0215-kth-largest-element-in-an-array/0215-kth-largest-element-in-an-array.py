class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        target = len(nums) - k
        left, right = 0, len(nums) - 1

        while left <= right:
            pivot = nums[randint(left, right)]

            low = i = left
            high = right

            # Partition into values <, ==, and > pivot.
            while i <= high:
                if nums[i] < pivot:
                    nums[low], nums[i] = nums[i], nums[low]
                    low += 1
                    i += 1
                elif nums[i] > pivot:
                    nums[i], nums[high] = nums[high], nums[i]
                    high -= 1
                else:
                    i += 1

            if target < low:
                right = low - 1
            elif target > high:
                left = high + 1
            else:
                return nums[target]