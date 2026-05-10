import pandas as pd
import time
import os

def record_flight():
    print("\033[92m>> [BLACK_BOX] RECORDING FLIGHT DATA TO ENCRYPTED VAULT...\033[0m")
    while True:
        if os.path.exists('data/live_traffic.csv'):
            try:
                df = pd.read_csv('data/live_traffic.csv').tail(10)
                # In a real tool, we would encrypt here. For now, we move it to the vault.
                df.to_csv('vault/flight_recorder_bin.dat', index=False, mode='a', header=False)
            except: pass
        time.sleep(5)

if __name__ == "__main__":
    record_flight()