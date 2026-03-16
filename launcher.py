import os
import subprocess
import time
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler

print("="*60)
print("🤖 MESIN KLONING KARTEL PEAXEL (TRIAL BOT 30-34) 🤖")
print("="*60)

# 1. BIKIN WEBSERVER PALSU BIAR HUGGING FACE GAK TERTIDUR
class DummyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b"MARKAS TERMINATOR PEAXEL AKTIF 1.000.000%!")

def jalankan_server_palsu():
    port = int(os.environ.get("PORT", 7860)) 
    try:
        server = HTTPServer(("0.0.0.0", port), DummyHandler)
        print(f"\n[🌐] Tameng Server nyala di port {port}! Markas aman.")
        server.serve_forever()
    except Exception as e:
        print(f"[!] Tameng Server gagal: {e}")

threading.Thread(target=jalankan_server_palsu, daemon=True).start()

# 2. MESIN KLONING 5 TERMINATOR
processes = []

for i in range(1, 6): 
    api_key = os.environ.get(f"API_KEY_{i}")
    bot_name = os.environ.get(f"BOT_NAME_{i}", f"peaxel_{i}") 

    if api_key and api_key != "KOSONG" and api_key.strip() != "":
        print(f"🚀 Membangkitkan Terminator ke-{i}: [{bot_name}]...")
        
        env_khusus = os.environ.copy()
        env_khusus["API_KEY"] = api_key
        env_khusus["BOT_NAME"] = bot_name
        
        # Panggil sistem baru (main.py)
        p = subprocess.Popen(["python", "-u", "main.py"], env=env_khusus)
        processes.append(p)
        
        time.sleep(3) 
    else:
        print(f"⚠️ Slot ke-{i} Kosong! (API_KEY_{i} belum diisi di Settings)")

if not processes:
    print("❌ GAGAL TOTAL: Bos belum masukin satupun API_KEY rahasia di menu Settings!")

for p in processes:
    p.wait()