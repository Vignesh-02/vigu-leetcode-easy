

# we can use a hash set

# Time Complexity - O(n)
# Space Complexity  - O(n)


def containsDuplicate(self, nums):
    hashset = set()

    for n in nums:
        if n in hashset:
            return True
        hashset.add(n)
    return False

s = Solution()
val = s.containsDuplicate([2,4,5,2,6,2])
print(val)