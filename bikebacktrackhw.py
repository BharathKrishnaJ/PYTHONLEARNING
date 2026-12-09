class Solution():
    n=4
    def bike(self,maze,row,col,path):
        if row<0 or col<0 or row>=self.n or col>=self.n:
            return False
        if maze[row][col]==0:
            return False
        if row==self.n-1 and col==self.n-1:
            print(path)
            return True
        if self.bike(maze,row+1,col,path+"D"):
            return True
        if self.bike(maze,row,col+1,path+"R"):
            return True
        if self.bike(maze,row-1,col,path+"U"):
            return True
        if self.bike(maze,row,col-1,path+"L"):
            return True
        maze[row][col]=1
        return False
    
maze=[[1,0,0,0],[1,1,0,1],[0,1,0,0],[1,1,1,1]]
s=Solution()
s.bike(maze,0,0,"")



