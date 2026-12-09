class Solution():
    def truckload(self,load,day):
         low=max(load)
         high=sum(load)
         while low<high:
            mid=low+(high-low)//2
            days=1
            current=0
            for i in load:
                if current+i>mid:
                    days+=1
                    current=0
                current+=i
        
            if days<=day:
                high=mid
            else:
                low=mid+1
         return low
s=Solution()
load=[1,2,3,4,5,6,7,8,9,10]
day=5
print(s.truckload(load,day)) 

