class Solution:
    def numDecodings(self, s: str) -> int:

        cache = {}

        def dfs(i: int) -> int:
            if i == len(s):
                return 1
            
            if s[i] == "0":
                return 0

            if i in cache:
                return cache[i]
            
            
            take_1 = dfs(i + 1)
            take_2 = 0
            if (i + 2) <= len(s) and int(s[i] + s[i + 1]) <= 26:
                take_2 = dfs(i + 2)
            
            cache[i] = take_1 + take_2
            return cache[i]

        return dfs(0)