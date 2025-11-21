original_price = input("Введите стоимость товара:")
or_pr = float(original_price)
discount_price = input("Скидка:")
des_pr = float(discount_price)
total_desc = or_pr * des_pr / 100
total_price = or_pr - total_desc
print(total_price)