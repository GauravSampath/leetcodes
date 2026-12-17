class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        pref = [2]*n
        suff = [2]*n
        d = nums[1]-nums[0]
        pref[0] = 1
        for i in range(2,len(nums),1):
            if nums[i]-nums[i-1] == d:
                pref[i] = pref[i-1]+1
            else:
                d = nums[i]-nums[i-1]
        d = nums[n-2]-nums[n-1]
        suff[n-1] = 1
        for i in range(n-3,-1,-1):
            if nums[i]-nums[i+1] == d:
                suff[i] = suff[i+1]+1
            else:
                d = nums[i]-nums[i+1]
        ans = max(max(pref),max(suff))
        for i in range(n):
            if i == 0:
                ans = max(ans,suff[i+1]+1)
            elif i == n-1:
                ans = max(ans,pref[i-1]+1)
            else:
                ans = max(ans,pref[i-1]+1,suff[i+1]+1)
                if (nums[i+1]+nums[i-1])%2 == 0:
                    d = (nums[i+1]-nums[i-1])//2
                    left = pref[i-1] if (i>=2 and nums[i-1]-nums[i-2] == d) else 1
                    right = suff[i+1] if(i+2<n and nums[i+2]-nums[i+1] == d) else 1
                    ans = max(ans,left+right+1)
        return ans