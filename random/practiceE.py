# def doubleNeighbors(s):
#     results = ""
#     low = s.lower()
#     for i in range(len(low)):
#         if low[i] == low[i+1]:
#             results += low[i] * 2
#     return results

def doubleNeighbors(s):
    result = ""
    for i in range(len(s)):
        result += i
        if i < len(s) - 1 and s[i] == s[i+1]:
            result += s[i]
    return s

s = "Hello"
print(doubleNeighbors(s))
