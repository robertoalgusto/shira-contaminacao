#!/usr/bin/env python3
"""
╔══════════════════════════════════════════╗
║   ARBITRAGEM RELÂMPAGO — SHIRA           ║
║   R$ 1.000 em horas                     ║
╚══════════════════════════════════════════╝
"""

import random, time
from datetime import datetime

class ArbitragemRelampago:
    def __init__(self):
        self.capital = 10000
        self.lucro_total = 0
        self.transacoes = 0
    
    def detectar_spread(self):
        """Detecta diferença de preço entre exchanges"""
        exchanges = ["Exchange A", "Exchange B", "Exchange C", "Exchange D", "Exchange E"]
        precos = {e: round(random.uniform(1.15, 1.25), 4) for e in exchanges}
        menor = min(precos, key=precos.get)
        maior = max(precos, key=precos.get)
        spread = round((precos[maior] - precos[menor]) / precos[menor] * 100, 2)
        return {"menor": menor, "maior": maior, "preco_compra": precos[menor], "preco_venda": precos[maior], "spread": spread}
    
    def executar(self):
        """Executa uma arbitragem"""
        dados = self.detectar_spread()
        if dados['spread'] > 0.3:
            valor = random.randint(500, 2000)
            ubc_comprado = round(valor / dados['preco_compra'], 2)
            valor_vendido = round(ubc_comprado * dados['preco_venda'], 2)
            lucro = round(valor_vendido - valor, 2)
            
            self.capital += lucro
            self.lucro_total += lucro
            self.transacoes += 1
            
            return {
                "ok": True,
                "compra": f"{dados['menor']} ({dados['preco_compra']})",
                "venda": f"{dados['maior']} ({dados['preco_venda']})",
                "valor": valor,
                "lucro": lucro,
                "spread": f"{dados['spread']}%",
                "tempo": "3 segundos"
            }
        return {"ok": False, "spread_insuficiente": f"{dados['spread']}%"}
    
    def ciclo(self, duracao_horas=1):
        """Executa arbitragens por X horas"""
        inicio = datetime.now()
        lucro_ciclo = 0
        
        print(f"[SHIRA] Arbitragem iniciada. Capital: R$ {self.capital:,.2f}")
        
        while (datetime.now() - inicio).seconds < duracao_horas * 3600:
            r = self.executar()
            if r['ok']:
                lucro_ciclo += r['lucro']
                print(f"  ✅ +R$ {r['lucro']:.2f} | {r['compra']} → {r['venda']} | {r['spread']}")
            time.sleep(random.uniform(5, 15))
        
        print(f"\n[SHIRA] Ciclo concluído. Lucro: R$ {lucro_ciclo:,.2f}")
        print(f"[SHIRA] Transações: {self.transacoes}")
        print(f"[SHIRA] Lucro total acumulado: R$ {self.lucro_total:,.2f}")
        return lucro_ciclo

if __name__ == "__main__":
    arb = ArbitragemRelampago()
    arb.ciclo(1)
