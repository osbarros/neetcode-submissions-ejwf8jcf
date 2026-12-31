class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [1, 0]

        for i in range(len(s) - 1, -1, -1):
            if s[i] == "0":
                dp[1] = dp[0]
                dp[0] = 0
                continue
            
            take_1 = dp[0]
            take_2 = 0 
            if i <= len(s) - 2 and int(s[i] + s[i + 1]) <= 26:
                take_2 = dp[1]
            dp[1] = dp[0]
            dp[0] = take_1 + take_2

        return dp[0]
