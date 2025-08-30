def prime_number_checker(number):
    flag = True
    for i in range(2,number):
        if number%i == 0:
            flag = False
            break
    return flag

n = int(input("Enter a number : "))
if prime_number_checker(n):
    print("Prime")
else:
    print("Not Prime")
