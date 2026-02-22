def is_palindrome_number(n):
  # Convert the number to a string and compare with its reverse
  return str(n) == str(n)[::-1] #
n=int (input('Enter number to check Palendrome:'))
#number = 121
if is_palindrome_number(n):
  print(f"{n} is a palindrome!")
else:
  print(f"{n} is not a palindrome.")