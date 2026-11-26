class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        if x < 10:
            return True

        #finding the highest power of 10 that is <= x
        derivator = 1
        while(x // derivator >= 10):
            derivator *= 10


        while x > 0 and derivator > 0:
            left = x // derivator
            right = x % 10

            if left != right:
                return False

            x = (x % derivator) // 10
            derivator //= 100

        return True

