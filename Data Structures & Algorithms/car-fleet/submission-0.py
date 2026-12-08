class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stats = [[p,s] for p,s in zip(position,speed)]

        stack = []
        for p, s in sorted(stats)[::-1]:
            time_curr = (target - p) / s
            if stack and (target - stack[-1][0])/stack[-1][1] >= time_curr:
                continue
            else:
                stack.append((p,s))
            
        return len(stack)
