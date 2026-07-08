class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        if x < 0:
            return False
        reversed_num = 0
        original_x = x
        while x > 0:
            reversed_num = reversed_num * 10 + x % 10
            x = x // 10
        return reversed_num == original_x


if __name__ == "__main__":
    solution = Solution()
    x = 121
    result = solution.isPalindrome(x)
    print(result)  # Output: True
