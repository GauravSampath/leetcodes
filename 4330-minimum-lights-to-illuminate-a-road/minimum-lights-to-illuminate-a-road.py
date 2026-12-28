class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        arr=[0]*(n+1)
        for i,j in enumerate(lights):
            if(j>0):
                left=max(0,i-j)
                right=min(n-1,i+j)
                arr[left]+=1
                arr[right+1]-=1
        visit=[0]*n
        curr=0
        for i in range(n):
            curr+=arr[i]
            visit[i]=curr
        res,i=0,0
        while(i<n):
            if visit[i]>0:
                i+=1
            else:
                res+=1
                i+=3
        return res