class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L = 0
        R = len(nums) - 1

        while L <= R:
            mid = (L + R) // 2
            if nums[mid] == target:
                return mid

            if nums[L] <= nums[mid]:
                if nums[L] <= target and target < nums[mid]:
                    R -= 1
                else:
                    L += 1
            elif nums[R] >= nums[mid]:
                if nums[mid] < target and target <= nums[R]:
                    L += 1
                else:
                    R -= 1

        return -1