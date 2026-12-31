class Solution:

    def encode(self, strs: List[str]) -> str:
        ans= "".join(each+"😊" for each in strs)
        print(ans)
        return ans

    def decode(self, s: str) -> List[str]:
        ans=[]
        temp=[]
        for each in s:
            if each!="😊":
                temp.append(each)
            else:
                ans.append("".join(temp))
                temp=[]
        return ans


        