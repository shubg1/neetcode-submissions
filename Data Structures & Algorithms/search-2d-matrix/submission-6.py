class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows,cols = len(matrix),len(matrix[0])
        print(rows,cols)
        top,bot = 0,rows-1
        row = 0
        while(top<=bot):
            row = (top+bot)//2
            print("mid",row)
            if matrix[row][-1]  < target:
                top=row+1
            elif matrix[row][0] > target:
                bot=row - 1
            else:
                print("break",row)
                break
        print("return",row)
        l,r=0,cols-1
        while(l<=r):
            mid = (l+r)//2
            if target> matrix[row][mid]:
                l= mid+1
            elif target < matrix[row][mid]:
                r = mid-1
            else:
                return True

            

        return False