class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        radiant=deque()
        dire=deque()
        for i in range(len(senate)):
            if senate[i]=='R':
                radiant.append(i)
            else:
                dire.append(i)
        while dire and radiant:
            if dire[0]<radiant[0]:
                radiant.popleft()
                x=dire.popleft()
                dire.append(x+len(senate))
            else:
                dire.popleft()
                x=radiant.popleft()
                radiant.append(x+len(senate))
        return "Radiant" if radiant else "Dire"