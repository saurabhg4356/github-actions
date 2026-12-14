def factorial(x):
  fact = 1
  for i in range(x+1):
    fact = fact * i
  return fact
    
print(factorial(5))
