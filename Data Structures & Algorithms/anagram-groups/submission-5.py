class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        all_current_strings = {}

        for s in strs:
            sorted_string = str(sorted(list(s)))

            if sorted_string in all_current_strings:
                all_current_strings[sorted_string].append(s)
            else:
                all_current_strings[sorted_string] = [s]
        
        final_list = []
        for _, v in all_current_strings.items():
            final_list.append(v)
        
        return final_list