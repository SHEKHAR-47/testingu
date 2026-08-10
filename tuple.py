#tuple


mytuple = ("apple" , "banana" , "cherry");

print(mytuple);

mytuple = (2 , "banana" , "cherry"); #withno

print(mytuple);


mytuple = ("apple" , "banana" , "apple" , "cherry");

print(mytuple);
print(len(mytuple))

mytuple = ("apple" , "banana" , "cherry");

print(mytuple[1]);
print(len(mytuple[1]))
mytuple = ("apple" , "banana" , "cherry" , "orange" , "Kiwi");

print(mytuple[1:4]);

#convert tuple to modify its internal data (tuple ---> list)

mytuple = ("apple" , "banana" , "cherry");

y = list(mytuple)
y[1] ="Kiwi"

mytuple=tuple(y)
print(mytuple)

mytuple = ("apple" , "banana" , "cherry");
y = list(mytuple)
y.append("orange") #to remove (y.remove)
thistuple = tuple(y)

mytuple = ("apple" , "banana" , "cherry");
y = ("orange",)
mytuple = mytuple+y

print(mytuple)


# unpacking tuple
fruits = ("apple" , "banana" , "cherry");

(green , yellow , red)=fruits
print(green)
print(yellow)
print(red)

fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

(green , yellow , *red)=fruits
print(green)
print(yellow)
print(red)

fruit = ("apple" , "banana" , "cherry");

for x in fruit:
    print(x)


#add and multiply

one = ("a" , "b" , "c")
two = (1 , 2 , 3)

total = one + two;
print(total);

fruit = ("apple" , "banana" , "cherry");

total = fruit *2

print(total)




