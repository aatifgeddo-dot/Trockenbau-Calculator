
import pandas as pd

# Sample data for drywall construction materials (Trockenbau)
materials = {
    "Material": [
        "Gipskartonplatte 12.5mm",
        "CW-Profil 75mm",
        "UW-Profil 75mm",
        "Schnellbauschrauben (1000 Stk)",
        "Spachtelmasse",
        "Mineralwolle Dämmung",
    ],
    "Unit": ["m2", "Meter", "Meter", "Box", "Sack", "m2"],
    "Price_EUR": [4.50, 3.20, 2.90, 12.50, 18.00, 9.80],
    "Stock_Available":,
}

df = pd.DataFrame(materials)

# Calculate total inventory value per item
df["Total_Value_EUR"] = df["Price_EUR"] * df["Stock_Available"]

# Save data to CSV file
df.to_csv("trockenbau_materials.csv", index=False, encoding="utf-8-sig")
print("Drywall materials table created successfully!")


