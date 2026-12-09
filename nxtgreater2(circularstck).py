class Solution:
    def nextgreater(self, nums):
        n = len(nums)
        if n == 0:
            return []
        res = [-1] * n
        stack = []  

        
        for i in range(2 * n-1,-1,-1):
            cur = nums[i % n]
            
            while stack and stack[-1] <= cur:
                stack.pop()
       
            if i < n:
                res[i] = stack[-1] if stack else -1
            stack.append(cur)
        return res
s=Solution()
nums=[1,2,1]
print(s.nextgreater(nums))