class Solution:

    def encode(self, strs: List[str]) -> str:
        
        if len(strs) == 0: return "#-#"
        
            
        return "#v#".join(strs) 


    def decode(self, s: str) -> List[str]:
        if s == "#-#": return []
        return s.split("#v#")