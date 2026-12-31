
class Solution(object):
    def isPalindrome(self, x):
        return str(x) == str(x)[::-1]
s = Solution()
n = int(input("Enter a number: "))
print(s.isPalindrome(n))