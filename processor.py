# list of raw items
raw_orders: list[str] = [
    "item_12",
    "item_09",
    "item_23",
    "",
    "item_17",
    "item_06",
    "item_10",
]
finished_orders: list[str] = []

print(f"starting queue size= {len(raw_orders)}")

while raw_orders:
    # remove the last item
    current_order = raw_orders.pop()

    # clean the data
    current_order.strip()

    # validation
    if current_order == "":
        print("found empty datd packet")
        continue

    # processing
    print(f"processing {current_order}")

    # finishing
    finished_orders.append(current_order)

print("\n processing complete")
print(f"sucssecfull orders = {len(finished_orders)}")
for order in finished_orders:
    print(f" >dispatched: {order}")
