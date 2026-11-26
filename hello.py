product = "Winlab"
price = 450
quantity = 3
total = price * quantity
discount = total * 0.15
final_price = total - discount
print(f"Товар: {product}, скидка {discount} руб., к оплате: {final_price} руб.")