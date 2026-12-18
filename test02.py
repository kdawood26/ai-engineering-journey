def gym_membership_fee(plan,is_student):
    if plan=="monthly":
        price=1500
    else:
        price=15000
    offer =price*.2
    if is_student==True:
        price=price-offer
    return price

print(gym_membership_fee("monthly",False))
print(gym_membership_fee("yearly",True))
print(gym_membership_fee("monthly",True))
