class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pn = [0] * (n + 1)
        pc = [0] * (n + 1)
        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]
        dp = [float('inf')] * (n + 1)
        dp[n] = 0
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                curr = (
                    (pn[j + 1] + k) * (pc[j + 1] - pc[i])
                    + dp[j + 1]
                    + k * (pc[n] - pc[j + 1])
                )
                dp[i] = min(dp[i], curr)
        return dp[0]