class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        n = len(numbers)
        left,right = 0,n-1
        while left<right:
            residual = target - numbers[left]
            if residual > numbers[right]:
                left+=1
            elif residual < numbers[right]:
                right-=1
            else:
                return [left+1, right+1]

        return [-1, -1]