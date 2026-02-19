class Solution:
    
    # Time Compelxity - O(n*m)

    # Space cpmplexity = O(m)
    
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        numberToIndex = { n:i for i,n in enumerate(nums1)}
        res = [-1] * len(nums1)

        for i in range(0, len(nums2)):
            if nums2[i] not in nums1:
                continue
            
            for j in range(i+1, len(nums2)):
                if nums2[j] > nums2[i]:
                    idx = numberToIndex[nums2[i]]
                    res[idx] = nums2[j]
                    #  for finding the next biggest element of values from num1 in num2
                    break
        return res


        # Time complexity - O(n+m) solution

    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
        numberToIndex = { n:i for i,n in enumerate(nums1)}
        res = [-1] * len(nums1)

        stack = []
        for i in range(len(nums2)):
            cur = nums2[i]
            while stack and cur > stack[-1]:
                val = stack.pop()
                idx = numberToIndex[val]
                res[idx] = cur
            if cur in numberToIndex:
                stack.append(cur)
        return res

