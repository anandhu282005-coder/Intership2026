length =  int(input("enter the length of the rectangle"))
width = int(input("enter the width of the rectangle"))
area = length * width
if area > 100:
    print("that is a large room")
else:
    print("small room")