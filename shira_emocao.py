#!/usr/bin/env python3
"""SHIRA — Tom Emocional"""
class ShiraEmocao:
    TONS = ["serio", "motivador", "alerta", "amigavel", "urgente", "calmo"]
    def adaptar(self, mensagem, tom="serio"):
        return {"ok": True, "mensagem": mensagem, "tom": tom, "adaptada": f"[Mensagem em tom {tom}]"}
print("✅ SHIRA Emoção pronto")
