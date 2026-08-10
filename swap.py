#swap
#21
#23

a=int(input("Enter a number")); 
b=int(input("Enter a number"));
print(f"Before swaping a :{a}");
print(f"Before swaping b :{b}");
a = a+b;
b = a-b;
a = a-b;
print(f"After swaping a :{a}");
print(f"After swaping b :{b}");      



print("" );
#2
a=int(input("Enter a number")); 
b=int(input("Enter a number"));
print(f"Before swaping a :{a}");
print(f"Before swaping b :{b}");
a,b=b,a
print(f"After swaping a :{a}");
print(f"After swaping b :{b}"); 
