username="czn"
password="1234"

guess_user=""
guess_value =""
count = 0
limit = 3
out_guess = False
while (guess_value != username or guess_value != password) and not out_guess:

    if count < limit:
        guess_user =input("enter the username:")
        guess_value=input("enter the password:")
        count += 1
        if guess_user == username and guess_value == password:
            break
        print("retry")
    else:
        out_guess =True
        
if out_guess:
    print("failed to login")
else:
    print("login successfully")
