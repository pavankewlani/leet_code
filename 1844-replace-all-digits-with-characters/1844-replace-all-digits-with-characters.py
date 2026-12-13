class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        chars = list(s)
        for i in range(len(chars)-1):
            if((ord(chars[i])>=97 and ord(chars[i])<=122 )and chars[i+1].isdigit()):
                rnum=ord(chars[i])+ int(chars[i+1])
                chars[i+1]=chr(rnum)
        s = "".join(chars)
        return s