import pandas as pd
import time
import os

def scan_network():
    print("\033[95m>> [NET_GUARD] SCANNING FOR UNAUTHORIZED BUS DEVICES...\033[0m")
    authorized_ids = ['NAV_PRIMARY', 'SECURE_BACKUP']
    
    while True:
        if os.path.exists('data/live_traffic.csv'):
            try:
                df = pd.read_csv('data/live_traffic.csv').tail(1)
                current_id = df.iloc[0]['System_ID'] if 'System_ID' in df.columns else 'NAV_PRIMARY'
                
                if current_id not in authorized_ids:
                    print(f"\033[91m>> [ALARM] UNAUTHORIZED DEVICE DETECTED: {current_id}\033[0m")
                    with open('logs/security_events.log', 'a') as f:
                        f.write(f"{time.ctime()}: Unauthorized Access by {current_id}\n")
            except: pass
        time.sleep(2)

if __name__ == "__main__":
    scan_network()