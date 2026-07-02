# ---------- Best Time to Buy and Sell Stock ----------

class MaxProfitSolution:
    def maxProfit(self, prices):
        buy = prices[0]
        profit = 0

        for price in prices:
            if price < buy:
                buy = price
            else:
                profit = max(profit, price - buy)

        return profit

obj1 = MaxProfitSolution()
print(obj1.maxProfit([7, 1, 5, 3, 6, 4]))



# ---------- Remove Duplicates from Sorted Array ----------

class RemoveDuplicatesSolution:
    def removeDuplicates(self, nums):
        if len(nums) == 0:
            return 0

        i = 0

        for j in range(1, len(nums)):
            if nums[j] != nums[i]:
                i += 1
                nums[i] = nums[j]

        return i + 1

obj2 = RemoveDuplicatesSolution()
nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
k = obj2.removeDuplicates(nums)
print(k)
print(nums[:k])



# ---------- Group Anagrams ----------

class GroupAnagramsSolution:
    def groupAnagrams(self, strs):
        groups = {}

        for word in strs:
            key = "".join(sorted(word))

            if key not in groups:
                groups[key] = []

            groups[key].append(word)

        return list(groups.values())



obj3 = GroupAnagramsSolution()
print(obj3.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))