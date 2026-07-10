import pandas as pd

df = pd.read_csv("clientes_sucios.csv")

filas_originales = len(df)

df["nombre"] = df["nombre"].str.strip().str.title()
df["email"] = df["email"].str.strip().str.lower()
df["ciudad"] = df["ciudad"].str.strip().str.title()
df["edad"] = df["edad"].astype("Int64")

df = df.drop_duplicates()

filas_finales = len(df)
duplicados_eliminados = filas_originales - filas_finales

df.to_csv("clientes_limpios.csv", index=False)

print(df.to_string())

print("\n--- REPORTE DE LIMPIEZA ---")
print(f"Filas originales: {filas_originales}")
print(f"Filas finales: {filas_finales}")
print(f"Duplicados eliminados: {duplicados_eliminados}")
valores_vacios = df.isna().sum()
print("\nValores vacíos por columna:")
print(valores_vacios)

with open("reporte_limpieza.txt", "w", encoding="utf-8") as archivo:
    archivo.write("--- REPORTE DE LIMPIEZA ---\n")
    archivo.write(f"Filas originales: {filas_originales}\n")
    archivo.write(f"Filas finales: {filas_finales}\n")
    archivo.write(f"Duplicados eliminados: {duplicados_eliminados}\n")
    archivo.write("\nValores vacíos por columna:\n")
    archivo.write(valores_vacios.to_string())