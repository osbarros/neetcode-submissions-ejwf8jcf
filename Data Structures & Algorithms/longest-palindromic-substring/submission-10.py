class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        best_L = 0
        best_R = 0


        for i in range(len(s)):
            #odd
            L = R = i
            while L >= 0 and R < len(s) and s[L] == s[R]:
                L -= 1
                R += 1
            
            if (R - 1) - (L + 1) > best_R - best_L:
                best_L = L + 1
                best_R = R - 1

            #even
            L = i
            R = L + 1
            while L >= 0 and R < len(s) and s[L] == s[R]:
                L -= 1
                R += 1
            
            if (R - 1) - (L + 1) > best_R - best_L:
                best_L = L + 1
                best_R = R - 1

        return s[best_L:best_R + 1]
        

        