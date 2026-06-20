# calculate total bill including tip
total = float(input('Bill amount: ')) * (1 + float(input('Tip %: ')) / 100)

# keep collecting payments until the bill is paid
while total > 0:
    pay = float(input(f'Remaining due ${total:.2f}, pay: '))
    if pay > 0:
        total -= pay
        # if customer pays more than the due amount, refund the difference
        if total < 0:
            print('Refund due:', f'${-total:.2f}')
            total = 0
        else:
            print('Remaining due:', f'${total:.2f}')

print('Paid. Thank you!')
