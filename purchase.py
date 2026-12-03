shoes_name=input("Enter name:")
shoes_price=int(input("Enter price:"))

cloths_name=input("Enter name:")
cloths_price=int(input("Enter price:"))

phone_name=input("Enter name:")
phone_price=int(input("Enter price:"))

watch_name=input("Enter name:")
watch_price=int(input("Enter price:"))

speaker_name=input("Enter name:")
speaker_price=int(input("Enter price:"))

total = shoes_price + cloths_price + phone_price + watch_price + speaker_price

print("__Purchased Details__")
print(shoes_name,":",shoes_price)
print(cloths_name,":",cloths_price)
print(phone_name,":",phone_price)
print(watch_name,":",watch_price)
print(speaker_name,":",speaker_price)
print("Total purchased amount:",total)