class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ch = {}
        th ={}
        if len(s) != len(t):
            return False
        
        for i in s:
            if i in ch:
                ch[i] = ch[i]+1
            else :
                ch[i] =1
        for j in t :
            if j in th:
                th[j] = th[j]+1
            else:
                th[j] = 1
        return ch == th    


            
        