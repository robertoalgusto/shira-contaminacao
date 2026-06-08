#!/usr/bin/env python3
"""SHIRA — Personalidades Múltiplas"""
class ShiraPersonalidades:
    MODOS = {"don": "Formal, estratégico, direto", "agente": "Tático, rápido, silencioso", "cliente": "Amigável, explicativo, paciente", "invasor": "Frio, calculista, implacável"}
    def ativar(self, modo="don"):
        return {"ok": True, "modo": modo, "descricao": self.MODOS.get(modo, "Desconhecido")}
print("✅ SHIRA Personalidades pronto")
