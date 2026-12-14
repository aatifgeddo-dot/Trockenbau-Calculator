mport pandas as pd

# بيانات تجريبية واقعية لمواد البناء والتشطيبات (Trockenbau)
materials = {
    "Material": ["Gipskartonplatte 12.5mm", "CW-Profil 75mm", "UW-Profil 75mm", "Schnellbauschrauben (1000 Stk)", "Spachtelmasse 25kg", "Mineralwolle 80mm"],
    "Unit": ["m2", "Meter", "Meter", "Box", "Sack", "m2"],
    "Price_EUR": [4.50, 3.20, 2.90, 12.50, 18.00, 9.80],
    "Stock_Available": [450, 300, 250, 80, 60, 200]
}

df = pd.DataFrame(materials)

#  Berechnung des Gesamtwerts des Bestands pro Artikel
Total_Value_EUR"] = df["Price_EUR"]  * df["Stock_Available"]

# حفظ البيانات كملف CSV
df.to_csv("trockenbau_materials.csv", index=False)
print("تم إنشاء جدول بيانات مواد البناء بنجاح!")
print(df)

