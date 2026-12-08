class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] #(temperature,index)
        ans = [0] * len(temperatures)
        for i in range(len(temperatures)):
            if stack and temperatures[i] > stack[-1][0]:
                while stack and temperatures[i] > stack[-1][0]:
                    temp, idx = stack.pop()
                    ans[idx] = i - idx

            stack.append((temperatures[i],i))
           
        return ans