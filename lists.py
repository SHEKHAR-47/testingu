#lists

li=["apple" , "banana" , "cherry"];
print(li);


print(len(li));

print(li[1])
print(li[0:2]);
print(li[:2]);


if "apple" in li:
    print("True");

    li[1] = "orange";
    print(li);

    li[1:3] = ["orange" , "Watermelon"]
    print(li);


li=["apple" , "banana" , "cherry"];
li.append("orange");
print(li);

li.insert(1,"orange");
print(li);


a=["apple" , "banana" , "cherry"];
b=["mango" , "pineaple" , "Watermelon"];
a.extend(b)
print(a);

li=["apple" , "banana" , "cherry"];
li.remove("apple");
print(li);

li=["apple" , "banana" , "cherry"];
li.pop(1);
print(li);

li=["apple" , "banana" , "cherry"];
for x in li:
    print(x);

    for i in range(len(li)):
        print(li[i]);



fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newli = []

for x in fruits:
    if "a" in x:
        newli.append(x)

        print(newli)



li=["apple" , "banana" , "cherry"];
print(li);

print(li[0])

print(len(li[0]))

        


