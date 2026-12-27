class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        n = len(numbers)
        left,right = 0,n-1
        
        while left<right and right<n:
            residual = target - numbers[left]
            
            if residual > numbers[right]:
                left+=1
            elif residual < numbers[right]:
                right-=1
            else: break

        return [left+1, right+1]