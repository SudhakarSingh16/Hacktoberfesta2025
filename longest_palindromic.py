def longest_palindromic(str, i, j, count):
   
    if i > j:
        return count

    
    if i == j:
        return count + 1

    
    if str[i] == str[j]:
        
        count = longest_palindromic(str, i + 1, j - 1, count + 2)
        return max(count, max(longest_palindromic(str, i + 1, j, 0), longest_palindromic(str, i, j - 1, 0)))

  
    return max(longest_palindromic(str, i + 1, j, 0), longest_palindromic(str, i, j - 1, 0))

str = "aaaabbaa"
n = len(str)


print(longest_palindromic(str, 0, n - 1, 0))
