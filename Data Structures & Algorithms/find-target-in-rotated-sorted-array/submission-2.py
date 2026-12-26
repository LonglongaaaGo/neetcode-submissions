class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if len(nums) == 1:
            return 0 if nums[0] == target else -1

        left, right = 0, len(nums)-1
        while left < right:

            mid = (left+right)//2 
            if nums[mid] == target: return mid

            if nums[left] <= nums[mid]:
                if nums[left]<= target and target< nums[mid]:
                    right = mid-1
                else:
                    left = mid +1
            else:
                if nums[right]>= target and target>nums[mid]:
                    left = mid +1
                else:
                    right = mid-1

        return left if nums[left] == target else -1
