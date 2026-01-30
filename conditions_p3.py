discount = 0
if festival_sale:
    if cart_value >= 5000:
        discount = 0.30
    elif cart_value >= 3000:
        discount = 0.20
    else:
        discount = 0.10
elif is_prime_member:
    if cart_value >= 4000:
        if payment_method == "card":
            discount = 0.25
        else:
            discount = 0.20
    else:
        discount = 0.10
elif has_coupon:
    if payment_method == "upi" and cart_value >= 2000:
        discount = 0.15
    else:
        discount = 0.05
else:
    discount = 0
final_amount = cart_value - (cart_value * discount)
print("Final Payable Amount:", final_amount)
