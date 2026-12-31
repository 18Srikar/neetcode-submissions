class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = []
        for each in strs:
            x = str(len(each)) + '!' + each
            ans.append(x)
        return "".join(ans)

    def decode(self, s: str) -> List[str]:
        ans = []
        num = []
        i = 0
        while i < len(s):
            if s[i] != '!':
                num.append(s[i])
                i += 1
            else:
                x = int("".join(num))
                ans.append(s[i + 1 : i + 1 + x])
                i += x + 1
                num = []
        return ans
