import requests

try:
    print("💱 Currency Converter")
    print("Example currencies: USD, INR, EUR, GBP, JPY")

    # Free API (no key required)
    url = "https://open.er-api.com/v6/latest/USD"
    response = requests.get(url)
    data = response.json()

    # Check API response
    if data["result"] != "success":
        print("❌ Failed to fetch exchange rates.")
        exit()

    rates = data["rates"]

    # User input
    amount = float(input("Enter amount: "))
    from_currency = input("From currency: ").upper()
    to_currency = input("To currency: ").upper()

    if from_currency not in rates or to_currency not in rates:
        print("❌ Invalid currency code.")
    else:
        # Conversion logic
        usd_amount = amount / rates[from_currency]
        converted_amount = usd_amount * rates[to_currency]

        print(f"\n✅ {amount} {from_currency} = {converted_amount:.2f} {to_currency}")

except ValueError:
    print("❌ Please enter a valid numeric amount.")

except requests.exceptions.RequestException:
    print("❌ Network error. Check your internet connection.")

except Exception as e:
    print("❌ An unexpected error occurred:", e)
