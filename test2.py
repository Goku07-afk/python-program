import os
print('=== STORE CHECKOUT SYSTEM ===\n')
# 1 value error
try:
    raw_quantity=input('enter item quantity to purchase:')
    quantity=int(raw_quantity)
    total_price='10.0'+5
    total_price=quantity*10.0
    print(f'subtotal for {quantity}items: ${total_price:.2f}\n')
except ValueError:
    print('valueError: invalid input! quantity must be a whole number.\n')   
    quantity=0
except TypeError:
    print('TypeError: cannot combine incompatible data types.\n')

# 2 zero error
promo_gifts=['keychain','sticker','tote bag']
try:
    discount=0
    discount_per_item=discount/quantity
    print(f'discount applied per item: ${discount_per_item:.2f}\n')
except ZeroDivisionError:
    print('ZeroDivisionError: cannot split a discount across 0 items!\n')

# 3 index error
try:
    choice_index=int(input('pick a promo gift index(0,1,or2):'))
    selected_gift=promo_gifts[choice_index]
    print(f'you selected:{selected_gift}\n')
except IndexError:
    print('IndexError: Invalid choice! thatitem index does not exixt in the list.\n')
except ValueError:
    print('ValueError: gift index must be a vaild number .\n')

#4 permission error          
try:
    with open("/system_receipt_test.txt", "w") as file:
        file.write("Receipt Data")
except PermissionError:
    print("❌ PermissionError: Access denied! Cannot write to a protected directory.\n")

#  5 NameError 
try:
    print(f"Receipt ID: {receipt_id}\n")
except NameError:
    print("❌ NameError: Variable 'receipt_id' is not defined anywhere in the script.\n")
print("=== Checkout Process Finished ===")