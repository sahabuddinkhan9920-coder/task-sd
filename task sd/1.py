def convert_temperature(value, unit):
    unit = unit.lower()

    # Convert everything to Celsius first
    if unit == "c":
        c = value
    elif unit == "f":
        c = (value - 32) * 5/9
    elif unit == "k":
        c = value - 273.15
    else:
        print("❌ Invalid unit! Please use C, F, or K.")
        return

    # Convert to other units
    f = (c * 9/5) + 32
    k = c + 273.15

    # Smart temperature analyzer
    if c < 0:
        msg = "❄️ Extremely Cold! Stay warm."
    elif 0 <= c < 20:
        msg = "🧥 Cool Weather. Light jacket recommended."
    elif 20 <= c < 30:
        msg = "😊 Pleasant and Comfortable."
    elif 30 <= c < 40:
        msg = "🥵 Hot Weather! Stay hydrated."
    else:
        msg = "🔥 Extreme Heat! Heatstroke risk."

    # Output
    print("\n🌡️ SMART TEMPERATURE ANALYZER")
    print("-----------------------------")
    print(f"• Celsius : {c:.2f} °C")
    print(f"• Fahrenheit : {f:.2f} °F")
    print(f"• Kelvin : {k:.2f} K")
    print("\n📌 Climate Analysis:", msg)


# MAIN PROGRAM
print("=== SMART TEMPERATURE CONVERTER ===")
value = float(input("Enter temperature value: "))
unit = input("Enter unit (C/F/K): ")

convert_temperature(value, unit)
