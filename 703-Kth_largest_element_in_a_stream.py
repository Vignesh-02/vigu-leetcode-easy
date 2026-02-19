# pop in min heap has logn
# removing element in array has log n


# n elements in array
# min heap keeps the min element at the top
# if n = 100, heapify the original array. length of minheap is now 100
# if you want the the 3rd largest element from the original array, then pop the heap 97 times. 


# the minheap of size k is always constant


# time complexity of constructor class - nlogn
# total time complexity - 0(logn + nlogn)
# add - logn
# pop -(n-k)nlogn

# pop in minheap removes the smallest element


# min heap will always have the smallest element at the root.
# we will have a min heap of k elements, with the kth largest of those elements always 
# at the root.
class KthLargest:
    def __init__(self, k, nums):
        self.minHeap, self.k = nums, k
        heapq.heapify(self.minHeap)

        # keep removing the smallest elements
        while len(self.minHeap) < k:
            heapq.heapop(self.minHeap)
# remove the small elements


# add the extra elements to the min heap 
    def add(self, val):
        heapq.heappush(self.minHeap, val)
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        return self.minHeap[0]
# input

kth_largest = KthLargest(3, [4, 5, 8, 2])
print(kth_largest.add(3))
print(kth_largest.add(9))
print(kth_largest.add(1))
print(kth_largest.add(7))

# output
# 4
# 5
# 5
# 7


# Every time the add function is called the code returns the kth largest element
