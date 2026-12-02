number=int(input("Enter a number: "))
temp=number
if temp==(rev(number)):
    print("The number is a palindrome")
else:
    print("The number is not a palindrome")

def rev(num):
    rev_num=0
    while(num>0):
        digit=num%10
        rev_num=rev_num*10+digit
        num=num//10
    return rev_num