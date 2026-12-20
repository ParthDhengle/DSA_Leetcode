class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        root={}
        for word in products:
            curr=root
            for c in word:
                if c not in curr:
                    curr[c]={'product':[]}
                curr=curr[c]
                curr['product'].append(word)
        ans=[]
        curr=root
        for c in searchWord:
            if c not in curr:
                ans.append([])
                curr={}
            else:
                curr=curr[c]
                lst=sorted(curr['product'])
                ans.append(lst[:3])
        return ans