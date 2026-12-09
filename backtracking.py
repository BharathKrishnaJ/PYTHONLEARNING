def max_path_sum(arr):
    rows= len(arr)
    cols=len(arr[0])

    def dfs(r, c):
        
        if r < 0 or r >= rows or c < 0 or c >= cols or arr[r][c] == 0:
            return 0

     
        if r == rows - 1 and c == cols - 1:
            return arr[r][c]

        val = arr[r][c]
        arr[r][c] = 0

       
        best_next = max(
            dfs(r + 1, c),  # Down
            dfs(r, c + 1),  # Right
        
        )

        arr[r][c] = val

        return val + best_next

    return dfs(0, 0)



matrix = [[5, 3, 2], [0, 8, 1], [4, 2, 9]]
print(max_path_sum(matrix)) 
