# Ex04 - 01
def splitPosNeg(T, N):
    TPOS = [x for x in T if x > 0]
    TNEG = [x for x in T if x < 0]
    return TPOS, TNEG

# Ex04 - 02
def Som_Chiff(n):
    return sum(int(digit) for digit in str(abs(n)))

def Som_Chiff_Rec(n):
    if n == 0:
        return 0
    return abs(n % 10) + Som_Chiff_Rec(n // 10)

# Ex04 - 03
def Decal_lettre_chaine(ch, l, n):
    n %= l
    return ch[n:] + ch[:n]

# Ex04 - 04
def nbrOccurrences(lst, N, el):
    if N == 0:
        return 0
    return (lst[N - 1] == el) + nbrOccurrences(lst, N - 1, el)

# Ex04 - 05
def SED(txt):
    return txt.lstrip()

def SEF(txt):
    return txt.rstrip()

def SEDF(txt):
    return txt.strip()

# Ex04 - 06
def isPalindrome(txt, start, end):
    if start >= end:
        return True
    if txt[start] != txt[end]:
        return False
    return isPalindrome(txt, start + 1, end - 1)

# Ex04 - 01
print("\nEx04 - 01")
T = [-5, 3, 0, -2, 7, -1, 4]
TPOS, TNEG = splitPosNeg(T, len(T))
print("List:", T)
print("Positive:", TPOS)
print("Negative:", TNEG)

# Ex04 - 02
print("\nEx04 - 02:")
n = 12345
print(f"Sum of digits of {n}: {Som_Chiff(n)}")
print(f"Sum of digits of {n} (rec): {Som_Chiff_Rec(n)}")

# Ex04 - 03
print("\nEx04 - 03")
ch = "abcdef"
n = 2
print(f"Original: {ch}, Decal par {n}: {Decal_lettre_chaine(ch, len(ch), n)}")

# Ex04 - 04
print("\nEx04 - 04")
lst = [1, 2, 3, 2, 4, 2, 5]
el = 2
print(f"Nbr occurrences de {el} dans {lst}: {nbrOccurrences(lst, len(lst), el)}")

# Ex04 - 05
print("\nEx04 - 05")
text = "   Hello, World!   "
print(f"Original: '{text}'")
print(f"SED(text): '{SED(text)}'")
print(f"SEF(text): '{SEF(text)}'")
print(f"SEDF(text): '{SEDF(text)}'")

# Ex04 - 06
print("\nEx04 - 06")
string = "madam"
print(f"'{string}' est palindrome? {isPalindrome(string, 0, len(string) - 1)}")
