class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        result = []
        queens = []
        columns = set()
        diagonals1 = set()  # row - col
        diagonals2 = set()  # row + col

        def backtrack(row):
            if row == n:
                result.append([
                    "." * col + "Q" + "." * (n - col - 1)
                    for col in queens
                ])
                return

            for col in range(n):
                if (
                    col in columns
                    or row - col in diagonals1
                    or row + col in diagonals2
                ):
                    continue

                queens.append(col)
                columns.add(col)
                diagonals1.add(row - col)
                diagonals2.add(row + col)

                backtrack(row + 1)

                queens.pop()
                columns.remove(col)
                diagonals1.remove(row - col)
                diagonals2.remove(row + col)

        backtrack(0)
        return result