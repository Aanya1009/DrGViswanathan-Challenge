def makeSmallestPalindrome(self, s: str) -> str:
        chars=list(s)
        left, right=0, len(chars)-1
        while left<right:
            if chars[left]!=chars[right]:
                smaller_char=min(chars[left], chars[right])
                chars[left]=smaller_char
                chars[right]=smaller_char
            left+=1
            right-=1
        return "".join(chars)