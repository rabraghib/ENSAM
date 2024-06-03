I=1 # A
R=37e-3 # Ohm
C=385 # J K−1 kg−1 
Text = 20 + 273.15 # K

def f(t, y):
  return ((I**2)*R)/(C)

a = 0; b=60*60*24 # 1 day
h = (b-a)/100
t = [i*h for i in range(int(a/h), int(b/h+1))] 

T=[Text]
for i in range(len(t)-1):
  T.append(T[i] + h*f(t[i], T[i]))

# Print the results
print('t','\t','T', sep='')
for i in range(0, len(T), len(T)//10):
  print('{:.2f}\t{:.3f}'.format(t[i], T[i]))

