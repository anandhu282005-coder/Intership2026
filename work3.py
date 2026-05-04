 

3.#write a function called  add_gst(price) that adds 18% gst to the price and return the final amount.

def add_gst(price):
    gst = price * 0.18
    final_amount = price + gst
    return final_amount
print(add_gst(100))
print(add_gst(250))