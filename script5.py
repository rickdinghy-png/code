def number(prompt, minimum=0, maximum=float("inf"), whole=False):
    while True:
        try:
            if whole:
                value = int(input(prompt))
            else:
                value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
        except ValueError:
            pass
        print("invalid number. try again.")
def yes(prompt):
    while True:
        answer = input(prompt + " (y/n): ").lower().strip()
        if answer == "y" or answer == "n":
            return answer == "y"
        print("enter y or n.")
def money(label, amount):
    print(f"{label}: ${amount:.2f}")
def base_ticket(age):
    if age < 13:
        return 9.5
    elif age <= 64:
        return 16.5
    else:
        return 11
def addition_charge(ticket_type):
    if ticket_type == 1:
        return 0
    elif ticket_type == 2:
        return 4.5
    else:
        return 10
def calculate(age, ticket_type, group_size, member=False):
    base = base_ticket(age)
    extra = addition_charge(ticket_type)
    subtotal = (base + extra) * group_size
    group_discount = subtotal * 0.10 if group_size >= 5 else 0
    after_group = subtotal - group_discount
    member_discount = after_group * 0.05 if member else 0
    net = after_group - member_discount
    hst = net * 0.13
    total = net + hst
    return base, extra, subtotal, group_discount, member_discount, net, hst, total
def main():
    orders = 0
    tickets = 0
    revenue = 0
    total_hst = 0
    total_discount = 0
    while yes("another ticket orde"):
        name = input("name: ")
        title = input("title: ")
        age = number("Age: ", 0, 120, True)
        group_size = number("tickets: ", 1, whole=True)
        print("1 standard, 2 3D, 3 VIP")
        ticket_type = number("type: ", 1, 3, True)
        member = yes("member?")
        base, extra, subtotal, group_discount, member_discount, net, hst, total = \
            calculate(age, ticket_type, group_size, member)
        print("\nrecipt:", name)
        print("title:", title)
        print("age:", "child" if age < 13 else ("adult" if age <= 64 else "senior"))
        money("base", base)
        money("addition", extra)
        money("subtotal", subtotal)
        money("group discount", group_discount)
        money("member discount", member_discount)
        money("net", net)
        money("HST", hst)
        money("total", total)
        orders += 1
        tickets += group_size
        revenue += total
        total_hst += hst
        total_discount += group_discount + member_discount
    print("\nfinal")
    print("orders:", orders)
    print("tickets:", tickets)
    money("discounts", total_discount)
    money("HST", total_hst)
    money("revenue", revenue)
main()