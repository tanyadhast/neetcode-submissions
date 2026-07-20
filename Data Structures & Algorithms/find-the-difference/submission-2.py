class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        dict_s = {}
        dict_t = {}
        for char_s in s:
            if char_s in dict_s:
                dict_s[char_s] += 1
            else:
                dict_s[char_s] = 1
        for char_t in t:
            if char_t in dict_t:
                dict_t[char_t] += 1
            else:
                dict_t[char_t] = 1
        #for key in dict_t:
            #if key not in dict_s:
                #return key
            #if key in dict_s:
                #dict_t[key] -= 1
            

        #NOTE TO SELF: "|" is union for a set, adds all elements into the set
        total_keys = set(dict_s.keys()) | set(dict_t.keys())
        
        for key in total_keys:
            #.get looks up a value in a dictionary and sees if the value is 0 in both dictionaries
            if dict_t.get(key, 0) != dict_s.get(key, 0):
                return key
        
        return ""
'''
print(findTheDifference("aaa", "aa"))
print(findTheDifference("car", "cars"))   
print(findTheDifference("", "cars"))  
print(findTheDifference("rest", "esrtb")) 
'''