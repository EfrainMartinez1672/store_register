import valuer as df
from definition import sell

sell()
total = sum(df.price)
print("--RESUMEN DE VENTAS DEL DIA--")
for dc in df.update:
    print(dc)
print("valuer total: ", total) 