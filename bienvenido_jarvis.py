#!/usr/bin/env python3
"""
Jarvis - Personal Voice Automation System
Developed by: Lucas Palacios
GitHub: @LucasPalacios

A personal voice assistant designed to streamline daily workflows on macOS.
Detects a wake word ("Hola Jarvis") and automatically opens browser windows, 
organizes applications side-by-side using AppleScript, and greets the user dynamically.
"""

import os
import sys
import time
import threading
import subprocess
import webbrowser
from datetime import datetime

import speech_recognition as sr
import pyttsx3

# ──────────────────────────────────────────────────────────────────────────────
#  Configuración
# ──────────────────────────────────────────────────────────────────────────────
YOUTUBE_URL    = "https://www.youtube.com/watch?v=pAgnJDJN4VA&list=RDpAgnJDJN4VA&start_radio=1"
def obtener_saludo():
    hora = datetime.now().hour
    if 4 <= hora < 12:
        saludo = "Buenos días"
    elif 12 <= hora < 20:
        saludo = "Buenas tardes"
    else:
        saludo = "Buenas noches"
    
    return f"¡{saludo}, señor Lucas! Todos sus sistemas están en línea y a su disposición."




# ──────────────────────────────────────────────────────────────────────────────
#  Secuencia de bienvenida
# ──────────────────────────────────────────────────────────────────────────────
def secuencia_bienvenida():
    print("\n🚀  Iniciando secuencia de bienvenida…\n")

    mensaje = obtener_saludo()
    hablar(mensaje)
    abrir_youtube()
    abrir_apps_lado_a_lado()

    print("\n✅  Secuencia completada.\n")


def hablar(texto: str):
    """TTS usando Microsoft Edge Neural Voices para emular al Jarvis de doblaje latino."""
    import tempfile
    import sys
    import subprocess
    import os
    print(f"  🔊  Diciendo: «{texto}»")

    edge_tts_bin = os.path.join(os.path.dirname(sys.executable), "edge-tts")
    
    try:
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
            tmp_name = tmp.name
        
        # 'Jorge' es la voz de Español (México). Alonso era profunda, pero Jorge
        # tiene la DICCION más cristalina, limpia y fluida (menos distorsión de bajo).
        voz = "es-MX-JorgeNeural"
        
        # Generar audio neuronal de Microsoft nativo, sin ralentización para evitar lo robótico
        subprocess.run([
            edge_tts_bin, 
            "--voice", voz, 
            "--text", texto, 
            "--write-media", tmp_name
        ], check=True, capture_output=True)
        
        # Reproducir con el reproductor nativo de macOS
        subprocess.run(["afplay", tmp_name])
        os.remove(tmp_name)

    except Exception as e:
        print(f"  [!] Falló edge-tts: {e}. Usando voz de emergencia (macOS say).")
        subprocess.run(["say", texto], capture_output=True)


def abrir_youtube():
    print(f"  🎵  Abriendo YouTube…")
    webbrowser.open(YOUTUBE_URL)
    time.sleep(1.2)  # deja que el navegador cargue antes de seguir


def abrir_apps_lado_a_lado():
    sw, sh = obtener_resolucion_pantalla()
    mitad = sw // 2

    # ── Abre Claude ──────────────────────────────────────────────────────────
    print("  🤖  Abriendo Claude…")
    subprocess.Popen(["open", "-a", "Claude"])
    time.sleep(1.8)

    # ── Abre Outlook ────────────────────────────────────────────────────────
    print("  📧  Abriendo Outlook…")
    subprocess.Popen(["open", "-a", "Microsoft Outlook"])
    time.sleep(1.8)

    # ── Abre WhatsApp ───────────────────────────────────────────────────────
    print("  💬  Abriendo WhatsApp…")
    subprocess.Popen(["open", "-a", "WhatsApp"])
    time.sleep(1.8)

    # ── Coloca ventanas lado a lado con AppleScript ──────────────────────────
    print("  🪟  Organizando ventanas…")
    applescript = f"""
    tell application "System Events"
        try
            tell process "Claude"
                set frontmost to true
                set position of window 1 to {{0, 0}}
                set size of window 1 to {{{mitad}, {sh}}}
            end tell
        end try
        try
            tell process "Microsoft Outlook"
                set frontmost to true
                set position of window 1 to {{{mitad}, 0}}
                set size of window 1 to {{{mitad}, {sh}}}
            end tell
        end try
    end tell
    """
    subprocess.run(["osascript", "-e", applescript], capture_output=True)


# ──────────────────────────────────────────────────────────────────────────────
#  Utilidades
# ──────────────────────────────────────────────────────────────────────────────
def obtener_resolucion_pantalla():
    try:
        out = subprocess.run(
            ["osascript", "-e",
             "tell application \"Finder\" to get bounds of window of desktop"],
            capture_output=True, text=True
        ).stdout.strip()
        parts = [int(x.strip()) for x in out.split(",")]
        return parts[2], parts[3]
    except Exception:
        return 1920, 1080


# ──────────────────────────────────────────────────────────────────────────────
#  Main
# ──────────────────────────────────────────────────────────────────────────────
def main():
    print("=" * 55)
    print("  🎤  Jarvis en línea. Di 'Hola Jarvis' para activar.")
    print("      (Ctrl+C para salir)")
    print("=" * 55)

    r = sr.Recognizer()
    
    try:
        with sr.Microphone() as source:
            print("  [⚙️] Ajustando ruido de fondo (silencio por favor)...")
            r.adjust_for_ambient_noise(source, duration=2.0)
            
            # 🚀 AJUSTES DE VELOCIDAD:
            # Hacemos que reconozca pausas mucho más rápido para no quedarse "grabando" ruido
            r.pause_threshold = 0.5            # Segundos de silencio para considerar que terminaste de hablar
            r.non_speaking_duration = 0.3      # Segundos para cortar el audio
            r.dynamic_energy_ratio = 1.5       # Se vuelve más estricto con los ruidos del entorno
            
            print("  [✅] Micrófono calibrado.\n")
            
            while True:
                print("👂  Escuchando…")
                try:
                    # Captura super rápida: si no hay voz en 1 segundo, vuelve a intentar sin trabarse. 
                    # Límite máximo de frase 3 segundos (para "Hola Jarvis").
                    audio = r.listen(source, timeout=1.5, phrase_time_limit=3)
                    
                    texto_detectado = r.recognize_google(audio, language="es-ES").lower()
                    print(f"  [🗣️] Escuché: '{texto_detectado}'")
                    
                    # Variantes probables del motor de Google
                    if "hola jarvis" in texto_detectado or "hola harvis" in texto_detectado or "a jarvis" in texto_detectado:
                        secuencia_bienvenida()
                        # Pausamos 2 segunditos para estabilizar y que no se auto-escuche
                        time.sleep(2)
                        print("\n==================================")
                        
                except sr.UnknownValueError:
                    # Murmullos o ruido que no es una palabra válida
                    pass
                except sr.WaitTimeoutError:
                    # No escuchó nada en mucho tiempo, seguimos en el loop
                    pass
                except sr.RequestError as e:
                    print(f"  [!] Error de conexión con el reconocimiento de voz: {e}")
                    
    except KeyboardInterrupt:
        print("\n\nHasta luego! 👋")
        sys.exit(0)
    except Exception as e:
        print(f"\n[!] Ocurrió un error con el micrófono: {e}")
        print("Asegúrate de haber instalado los permisos de micrófono para tu Terminal/Antigravity.")


if __name__ == "__main__":
    main()
