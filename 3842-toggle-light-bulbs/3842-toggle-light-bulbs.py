
class Solution(object):
    def toggleLightBulbs(self, bulbs):
        stack = []

        for bulb in bulbs:
            if bulb in stack:
                stack.remove(bulb)
            else:
                stack.append(bulb)

        return sorted(stack)
