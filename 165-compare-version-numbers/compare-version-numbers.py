class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        sep_1, sep_2 = version1.split("."), version2.split(".")
        n1, n2 = len(sep_1), len(sep_2)
        i = 0
        while i < n1 and i < n2:
            if int(sep_1[i]) < int(sep_2[i]):
                return -1
            if int(sep_1[i]) > int(sep_2[i]):
                return 1
            i += 1
        while i < n1:
            if int(sep_1[i]) > 0:
                return 1
            i += 1
        while i < n2:
            if int(sep_2[i]) > 0:
                return -1
            i += 1
        return 0