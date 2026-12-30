class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        bag={}
        for each in strs:
            temp="".join(sorted(each))
            if temp not in bag:
                bag[temp]=[each]
            else:
                bag[temp].append(each)
        return (list(bag.values()))
  
                

            
        