1.#login checker
#write a function called login(username,password) that return "login successfull" ,  if username is admin and password is 1234.
#otherwise return ivalid login
 
def login(username , password):
    if username == "admin" and password == 1234:
        return "login successfull"
    else:
        return "invalid login"
print(login("admin" , 1234))
print(login("user" , 5555)) 