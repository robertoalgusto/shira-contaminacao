#!/usr/bin/env python3
"""SHIRA — Reinvestimento Composto"""
class ShiraReinvest:
    def __init__(self):
        self.capital = 1000
        self.juros_acumulados = 0
    def composto(self, meses=12, taxa_mensal=0.05):
        for m in range(meses):
            rendimento = self.capital * taxa_mensal
            self.capital += rendimento
            self.juros_acumulados += rendimento
        return {"ok": True, "capital_final": round(self.capital, 2), "juros_acumulados": round(self.juros_acumulados, 2), "meses": meses}
print("✅ SHIRA Reinvest pronto")
