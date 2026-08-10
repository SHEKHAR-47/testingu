print('Hello world');

print("Hello World");

print("He is called 'Johny'");
print('He is called "Johny"');

a = "Hello World";
print(a);

a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua. """
print(a);


a = "Hello world";
print(a[1]);

for x in "banana":
    print(x);


a = "hello world";
print(len(a));


b = "Hello world";
print("world" in b);

#slicing

b = "Hello World" #e included and o excluded cuz it is less than 4;
print(b[1:4]);

b = "Hello World";
print(b[:5]);

b = "Hello World";
print(b[-5:-2]);

b = "Hello World" #converts uppercase alphabets to lowercase
print(b.lower());

b = "Hello World"; #converts lowercase alphabets to uppercase
print(b.upper());

b = " Hello World "; #removes the extra spaces from the starting and ending of a string
print(b.strip());

b = "Hello World"
print(b.replace("H", "J"));




a= "hello"
b= "world"
c= a+" "+b;
print(c)

age=36;
a = f"My name is john I am {age}";
print(a);

a = "My name is John I am" ,36, "years old";
print(a);
