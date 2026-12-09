class Solution:
    def climb(self, n):
        if n==0 or n==1:
            return 1
        return self.climb(n-1)+self.climb(n-2)

s=Solution()
n=4
print(s.climb(n))