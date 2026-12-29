class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n<=2: return 0;

        left,right = 0,n-1

        left_max,right_max = 0,0
        area = 0 
        while left<right:
            left_max = max(left_max,height[left])
            right_max = max(right_max,height[right])            

            if left_max<right_max:
                height_ = left_max - height[left]
                left+=1
            else:
                height_ = right_max - height[right]
                right-=1

            area+=height_

        return area



        

        