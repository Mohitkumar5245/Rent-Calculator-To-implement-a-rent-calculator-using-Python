def rent_calculator():
    print("🏠 Rent Calculator")

    # inputs
    rent = float(input("Enter monthly rent amount: "))
    months = int(input("Enter number of months: "))
    food = float(input("Enter monthly food cost: "))
    water = float(input("Enter monthly water cost: "))
    electricity = float(input("Enter monthly electricity cost: "))
    persons = int(input("How many persons live: "))

    # totals
    total_rent = rent * months
    total_food = food * months
    total_water = water * months
    total_electricity = electricity * months

    total_expenses = total_food + total_water + total_electricity
    grand_total = total_rent + total_expenses

    # per person cost
    cost_per_person = grand_total / persons if persons > 0 else grand_total

    # results
    print(f"\n--- Rent Summary ({months} months) ---")
    print(f"Rent: ${total_rent:.2f}")
    print(f"Food: ${total_food:.2f}")
    print(f"Water: ${total_water:.2f}")
    print(f"Electricity: ${total_electricity:.2f}")
    print(f"Total Living Expenses (Food + Water + Electricity): ${total_expenses:.2f}")
    print(f"💰 Grand Total: ${grand_total:.2f}")
    print(f"👥 Cost per person: ${cost_per_person:.2f}")

# run program
if __name__ == "__main__":
    rent_calculator()
