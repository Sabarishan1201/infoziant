class BinarySearchSolution:
    def search(self, nums, target):
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1

        return -1


obj = BinarySearchSolution()
nums = [-1, 0, 3, 5, 9, 12]
print(obj.search(nums, 9))  
print(obj.search(nums, 2))  

class SearchInsertSolution:
    def searchInsert(self, nums, target):
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return left

obj = SearchInsertSolution()
print(obj.searchInsert([1, 3, 5, 6], 5))
print(obj.searchInsert([1, 3, 5, 6], 2))
print(obj.searchInsert([1, 3, 5, 6], 7))
print(obj.searchInsert([1, 3, 5, 6], 0))



class RotatedBinarySearchSolution:
    def search(self, nums, target):
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            # Left half is sorted
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1

            # Right half is sorted
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


obj = RotatedBinarySearchSolution()
print(obj.search([4,5,6,7,0,1,2], 0))
print(obj.search([4,5,6,7,0,1,2], 3))
print(obj.search([1], 0))