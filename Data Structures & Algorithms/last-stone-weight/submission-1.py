class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        stones.sort(reverse=True)
        
        while len(stones)>1:

            val = stones.pop(0)
            val2 = stones.pop(0)
            if val == val2: continue
            if val > val2: stones.append(val-val2)
            else: stones.append(val2-val)

            stones.sort(reverse=True)
        
        if len(stones) == 1:return stones[0]
        return 0