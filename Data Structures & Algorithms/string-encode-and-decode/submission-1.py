class Solution:

    def encode(self, strs):
        result=""
        for word in strs:
            result+=str(len(word))+'#'+word
        return result
    def decode(self,encode_string):
        decode_strs=[]
        i=0
        while i<len(encode_string):
            j=i
            while encode_string[j] !='#':
                j+=1
            length = int(encode_string[i:j])

            word = encode_string[j+1 : j+1+length]

            decode_strs.append(word)

            i = j + 1 + length

        return decode_strs
    strs = ["Hello", "World"]
