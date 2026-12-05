"""with turning it to string"""
class Solution1:
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        return s == s[::-1]
    
"""without turning it to string"""
"""the idea -> % division by 10 to get last number and adding it into a new value .""" 
class Solution2:
    def isPalindrome(self, x: int) -> bool:
        #edge case of <0
        if x< 0:
            return False
        reversed_num = 0 
        copy_x = x
        while x > 0:
            reversed_num =  (reversed_num*10) + (x%10)
            x //= 10
        return reversed_num == copy_x

if __name__ == "__main__":
    sol = Solution2()                 

    print(sol.isPalindrome(121))      # expected True
    print(sol.isPalindrome(-121))     # expected False
    print(sol.isPalindrome(10))       # expected False
    print(sol.isPalindrome(0))        # expected True
    
