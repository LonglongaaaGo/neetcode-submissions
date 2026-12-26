class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        if n<2: return 0

        left = 0
        right = n-1

        max_ar= 0
        while left < right:

            ar = (right - left)*min(heights[left],heights[right]) 
            max_ar = max(max_ar,ar)

            if heights[left]< heights[right]:
                left+=1
            else: 
                right-=1

        return max_ar
    



        