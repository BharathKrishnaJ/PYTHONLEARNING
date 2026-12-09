class Solution:
    def nested(self, n):
        if n>0 and n<=100:
            return self.nested(self.nested(n+11))
        elif n>100:
            return n-10
s=Solution()
n=int(input("enter number:"))
print(s.nested(n))
