class Solution:
    def intToRoman(self, num: int) -> str:
        n=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
        ch=['M','CM','D','CD','C','XC','L','XL','X','IX','V','IV','I']
        i=0
        res=""
        while num>0:
            ans=num-n[i]
            if ans<0:
                i+=1
            else:
                res+=ch[i]
                num-=n[i]
            
        return res

        