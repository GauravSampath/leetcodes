class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        ans=0
        for x in s:
            freq[x]=freq.get(x,0)+1
        freq=sorted(freq.items(),key=lambda x: x[1])   
        if k<len(freq):
            num=len(freq)-k
            for a,b in freq:
                if num>0:
                    ans+=b
                    num-=1
            return ans    
        else:
            return 0       