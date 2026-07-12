import re 
import os 

class Password_Engine:
    _common_passwords_cache = None     

    def normalize_case_and_leet(self, passwd: str):
        result = []
        leet_map = {
            "@" : "a",
            "0" : "o",
            "$" : "s",
            "3" : "e",
            "1" : "i",
            "7" : "t",
            "4" : "a",
            "8" : "b",
            "6" : "g",
            "9" : "g"
        }

        for ch in passwd:
            if ch in leet_map:
                result.append(leet_map[ch])
            else:
                result.append(ch)
        
        return "".join(result).lower()
    

    def normalize_pattern(self, passwd: str):
        match = re.search(r'\d+[^a-zA-Z0-9]*$', passwd)
        if match:
            trailing_digits = match.group()
            body = passwd[:match.start()]
        else:
            trailing_digits = ""
            body = passwd
        cleaned = self.normalize_case_and_leet(body) + trailing_digits
        digits_found = re.findall(r'\d+',cleaned)
        symbols_found = re.findall(r'[^a-zA-Z0-9]+',cleaned)
        skeleton = re.sub(r'\d+',"#",cleaned)
        skeleton = re.sub(r'[^a-zA-Z0-9#]+','*',skeleton)

        return skeleton,digits_found,symbols_found
    
    def is_mutation(self,passwd1: str, passwd2: str):
        result = {}
        skeleton1, digits1, symbols1  = self.normalize_pattern(passwd1)
        skeleton2, digits2, symbols2  = self.normalize_pattern(passwd2)

        if skeleton1 != skeleton2:
            return {"is_mutated" : False}
        else:
            result['is_mutated'] = True
            result['skeleton'] = skeleton1
            result['old_digits'] = digits1
            result['new_digits'] = digits2
            result['old_symbols'] = symbols1
            result['new_symbols'] = symbols2
        return result 


        
    def group_by_pattern(self,passwd: list[str]):
        group = {}
        for pw in passwd:
            skeleton, digits, symbols = self.normalize_pattern(pw)
            if skeleton not in group:
                group[skeleton] = []
            group[skeleton].append(pw)
        return group
    
    def summarize_reuse(self,group : dict):
        summary = {}

        for skeleton,passwd in group.items():
            if len(passwd) > 1:
                summary[skeleton] = {
                    "count" : len(passwd),
                    "passwords" : passwd
                }
        return summary
    
    def load_common_passwords(self):
        if Password_Engine._common_passwords_cache is None:
            path = os.path.join(os.path.dirname(__file__),"data","common_passwords.txt")
            with open(path) as f:
                Password_Engine._common_passwords_cache = {
                    line.strip().lower()
                    for line in f 
                }
        
        return Password_Engine._common_passwords_cache

        
