class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        min_del=0
        while len(d)>k:    
            min_key=min(d,key=lambda k:d[k])
            min_del+=1
            d[min_key]-=1
            if d[min_key]==0:
                del d[min_key]
        return min_del


