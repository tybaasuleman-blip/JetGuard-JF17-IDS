import pandas as pd
import random
import time
import os
import threading

# Create data directory if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Clear old session data and kill signals
for f in ['data/live_traffic.csv', 'data/backup_nav.csv', 'data/kill_switch.signal']:
    if os.path.exists(f): os.remove(f)

def generate_backup_bus():
    """Simulates a secure, internal backup bus that cannot be hacked."""
    backup_file = 'data/backup_nav.csv'
    alt = 30000.0
    while True:
        alt += random.uniform(-0.5, 0.5) 
        packet = {
            'Timestamp': time.strftime('%H:%M:%S'), 
            'Altitude_FT': round(alt, 2), 
            'Bus_Status': 'SECURE_BACKUP'
        }
        df = pd.DataFrame([packet])
        df.to_csv(backup_file, mode='a', index=False, header=not os.path.exists(backup_file))
        time.sleep(1)

def simulate_primary_bus():
    """Simulates the primary avionics bus which is vulnerable to hacking."""
    primary_file = 'data/live_traffic.csv'
    altitude = 30000.0
    print("--- JF-17 DUAL-BUS SYSTEM ACTIVE ---")

    while True:
        altitude += random.uniform(-2.0, 2.0)
        status = "PRIMARY_ACTIVE"

        # THE HACK: Every 20 seconds, inject a malicious packet
        if int(time.time()) % 20 == 0:
            altitude = 150.0 # Sudden crash spoof
            status = "INJECTED_PACKET"
            print(">>> [ATTACK] Malicious data injected into Primary Bus!")

        packet = {
            'Timestamp': time.strftime('%H:%M:%S'),
            'Altitude_FT': round(altitude, 2),
            'Bus_Status': status
        }
        df = pd.DataFrame([packet])
        df.to_csv(primary_file, mode='a', index=False, header=not os.path.exists(primary_file))
        time.sleep(1)

if __name__ == "__main__":
    # Start the secure backup in the background (Thread)
    threading.Thread(target=generate_backup_bus, daemon=True).start()
    # Run the primary simulation in the main thread
    simulate_primary_bus()