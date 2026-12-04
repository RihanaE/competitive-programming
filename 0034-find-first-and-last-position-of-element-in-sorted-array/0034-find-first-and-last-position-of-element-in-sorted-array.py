class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def find_bound(first):
            left, right = 0, len(nums) - 1
            result = -1

            while left <= right:
                mid = left + (right - left) // 2

                if nums[mid] < target:
                    left = mid + 1
                elif nums[mid] > target:
                    right = mid - 1
                else:
                    result = mid

                    if first:
                        right = mid - 1
                    else:
                        left = mid + 1

            return result

        return [find_bound(True), find_bound(False)]