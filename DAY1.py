# ------------------- Two Sum -------------------

class TwoSumSolution:
    def twoSum(self, nums, target):
        seen = {}

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in seen:
                return [seen[complement], i]

            seen[nums[i]] = i

obj1 = TwoSumSolution()
print(obj1.twoSum([2, 7, 11, 15], 9))


# ------------------- Palindrome Number -------------------

class PalindromeSolution:
    def isPalindrome(self, x):
        s = str(x)
        return s == s[::-1]

obj2 = PalindromeSolution()
print(obj2.isPalindrome(121))
print(obj2.isPalindrome(-121))


# -------- Longest Substring Without Repeating Characters --------

class LongestSubstringSolution:
    def lengthOfLongestSubstring(self, s):
        seen = set()
        left = 0
        max_len = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            max_len = max(max_len, right - left + 1)

        return max_len


obj3 = LongestSubstringSolution()
print(obj3.lengthOfLongestSubstring("abcabcbb"))