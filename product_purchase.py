def product_purchase(smartwatch_price, smartphone_price, shoes_price):
    return smartwatch_price + smartphone_price + shoes_price

shoes_price = 100
smartphone_price = 200
smartwatch_price = 300

total = product_purchase(smartwatch_price, smartphone_price, shoes_price)
print("Total price of all products:", total)

bluetooth_speaker_price = 150
total_with_speaker = product_purchase(smartwatch_price, smartphone_price, shoes_price) + bluetooth_speaker_price
print("Total price of all products including Bluetooth speaker:", total_with_speaker)


