amount = float(input("Enter order amount: "))
membership = input("Are you a member? (yes/no): ")
membership = membership.lower()
if amount < 0 or amount > 100000:
    print("Invalid order amount")
else:
    if amount >= 5000:
        discount = 15
    elif membership == "yes" and amount >= 2000:
        discount = 10
    else:
        discount = 0
    discount_amount = amount * discount / 100

    final_amount = amount - discount_amount

    print("Original amount: Rs.", amount)
    print("Discount percentage:", discount, "%")
    print("Discount amount: Rs.", discount_amount)
    print("Final payable amount: Rs.", final_amount)

    if discount > 0:
        print("Eligibility: Eligible for discount")
    else:
        print("Eligibility: No discount")
