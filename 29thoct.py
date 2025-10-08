#creating a multiplication times table
number= 7

for no in range(1,10):
    print(f'{number} x no = {number * no}')



#finding even numbers within a range of numbers
for even_no in range(1,30):
    if even_no % 2==0:
        print(f'{even_no} is an even number')

for odd_no in range(1,30):
    if odd_no % 2!=0:
        print(f'{odd_no} is an odd number')

for prime_no in range(1, 30):
    if prime_no > 1:  # Prime numbers are greater than 1
        for i in range(2, int(prime_no ** 0.5) + 1):
            if (prime_no % i) == 0:
                break
        else:
            print(f'{prime_no} is a prime number')