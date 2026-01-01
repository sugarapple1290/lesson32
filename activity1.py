#Write a program that keeps asking the user for a password until the correct password is entered.
i="haha"
password=input("Enter a password:")
while i!=password:
    print("incorrect password,try again:")
    incorrect=input("enter the password again:")
    