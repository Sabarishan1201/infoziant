class TownJudgeSolution:
    def findJudge(self, n, trust):
        score = [0] * (n + 1)

        for a, b in trust:
            score[a] -= 1      # a trusts someone
            score[b] += 1      # b is trusted

        for i in range(1, n + 1):
            if score[i] == n - 1:
                return i

        return -1


# -------- Driver Code --------
n = int(input("Enter number of people: "))

m = int(input("Enter number of trust relationships: "))

trust = []
print("Enter each trust pair (a b):")
for _ in range(m):
    a, b = map(int, input().split())
    trust.append([a, b])

obj = TownJudgeSolution()
print("Town Judge:", obj.findJudge(n, trust))

class RansomNoteSolution:
    def canConstruct(self, ransomNote, magazine):
        count = {}

        # Count letters in magazine
        for ch in magazine:
            count[ch] = count.get(ch, 0) + 1

        # Check if ransomNote can be formed
        for ch in ransomNote:
            if ch not in count or count[ch] == 0:
                return False
            count[ch] -= 1

        return True


# -------- Driver Code --------
ransomNote = input("Enter ransom note: ")
magazine = input("Enter magazine: ")

obj = RansomNoteSolution()

if obj.canConstruct(ransomNote, magazine):
    print("Output: True")
else:
    print("Output: False")


class NumberOfIslandsSolution:
    def numIslands(self, grid):
        if not grid:
            return 0

        rows = len(grid)
        cols = len(grid[0])
        islands = 0

        def dfs(r, c):
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == "0":
                return

            grid[r][c] = "0"

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    islands += 1
                    dfs(r, c)

        return islands


# -------- Driver Code --------
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

grid = []

print("Enter the grid row by row (Example: 11010):")

for _ in range(rows):
    row = list(input())
    grid.append(row)

obj = NumberOfIslandsSolution()
print("Number of Islands:", obj.numIslands(grid))