#imprima de 1 a 100 substituindo multiplos de 3
#por "Fizz" e de 5 por "Buzz" e ambos por "FizzBuzz"


for i in range (1,101):
    if i%3==0 and i%5==0:
        print("FizzBuzz")
    elif i%3==0:
        print ("Fizz")
    elif i%5==0:
        print ("Buzz")
    else:
        print (i)
    
