class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_window = []
        q = collections.deque()
        l = 0
        #start iterating through
        for r in range(len(nums)):
            #we want the left most value to be maintained as the greatest current value in the window
            while q and nums[q[-1]] < nums[r]:
                    q.pop()
            
            q.append(r)

            #make sure that we remove the left when it's out of scope
            if l > q[0]:
                q.popleft()

            #just append the left most during each iteration
            if r + 1 >= k:
                max_window.append(nums[q[0]])
                l += 1

        return max_window
