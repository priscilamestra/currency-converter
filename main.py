import math

from currency_converter import brl_to

print("Conversor de Moedas em tempo real (base BRL)")

try:
    valor = float(input("Digite um valor em reais (BRL): "))
except ValueError:
    raise SystemExit("Erro: digite um valor numérico em reais.") from None

if not math.isfinite(valor) or valor <= 0:
    raise SystemExit("Erro: digite um valor finito maior que zero.")

moeda = input("Para qual moeda? (USD/EUR/GBP/CHF): ")

try:
    resultado = brl_to(moeda, valor)
    print(f"R$ {valor:.2f} = {resultado:.2f} {moeda.upper()}")
except Exception as e:
    print("Erro:", e)