def prod_shift_iter(N, M):
  if N == 0 or M == 0:
    return 0
  
  result = 0
  while N > 0:
    if N % 2 == 1:
      result += M
    M *= 2
    N //= 2
  return result

def prod_shift_rec(N, M):
  if N == 0 or M == 0:
    return 0
  if N == 1:
    return M
  
  if N % 2 == 0:
    return prod_shift_rec(N//2, M*2)
  return M + prod_shift_rec(N//2, M*2)

print("Test cases from question 1:")
print(f"N=21, M=5: {prod_shift_iter(21, 5)}")
print(f"N=107, M=3: {prod_shift_iter(107, 3)}")
print(f"N=5, M=21: {prod_shift_iter(5, 21)}")

print()

N = int(input("Enter N: "))
M = int(input("Enter M: "))

if N < 0 or M < 0:
    print("Please enter positive integers only.")
else:
  if M < N:
    N, M = M, N
  print(f"Result: {prod_shift_iter(N, M)}")
