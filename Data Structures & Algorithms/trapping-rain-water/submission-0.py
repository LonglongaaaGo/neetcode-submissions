class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n<=2: return 0;

        left,right = 0,n-1

        left_max,right_max = height[left],height[right]
        area = 0 
        while left<right:
            if left_max<right_max:
                left+=1
                height_ = max(left_max - height[left],0)
                left_max = max(left_max,height[left])
            else:
                right-=1
                height_ = max(right_max - height[right],0)
                right_max = max(right_max,height[right])            
            area+=height_

        return area



        

        