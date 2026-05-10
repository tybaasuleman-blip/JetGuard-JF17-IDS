import pandas as pd
import time
import os
import winsound
import numpy as np

# Global state
WAS_HACKED = False
ALTITUDE_HISTORY = [] # Buffer for Trend Analysis

def trigger_kill_switch():
    with open('data/kill_switch.signal', 'w') as f:
        f.write("FAILOVER_ENGAGED")
    # High-intensity alarm
    for _ in range(5):
        winsound.Beep(3000, 100)
        time.sleep(0.05)

def start_monitor():
    global ALTITUDE_HISTORY
    primary_file = 'data/live_traffic.csv'
    last_alt = None
    kill_engaged = False

    print("--- JETGUARD IDS v3.0: HEURISTIC TREND ANALYSIS ---")
    print(">> STATUS: Monitoring for Stealth Drift & Hard Spoofs...")

    while True:
        if os.path.exists(primary_file) and not kill_engaged:
            # Check for global reset (if you delete the file manually)
            if not os.path.exists('data/kill_switch.signal'):
                kill_engaged = False
            
            try:
                df = pd.read_csv(primary_file)
                if not df.empty:
                    curr_alt = df.iloc[-1]['Altitude_FT']
                    
                    # 1. ADD TO MEMORY (Keep last 10 seconds)
                    ALTITUDE_HISTORY.append(curr_alt)
                    if len(ALTITUDE_HISTORY) > 10:
                        ALTITUDE_HISTORY.pop(0)

                    # 2. DETECTION A: THE HARD SPOOF (Sudden jump)
                    if last_alt is not None:
                        if abs(curr_alt - last_alt) > 2000:
                            print("\033[91m[!!!] ALERT: HARD SPOOF DETECTED\033[0m")
                            trigger_kill_switch()
                            kill_engaged = True

                    # 3. DETECTION B: THE STEALTH DRIFT (Trend analysis)
                    if len(ALTITUDE_HISTORY) == 10:
                        # Calculate the 'Trend' (Difference between start and end of 10s)
                        total_drift = abs(ALTITUDE_HISTORY[-1] - ALTITUDE_HISTORY[0])
                        
                        # If we drifted more than 40ft in 10s with NO pilot input
                        # (In a real jet, this is compared against the 'Commanded' altitude)
                        if total_drift > 45: 
                            print(f"\033[91m[!!!] ALERT: STEALTH DRIFT DETECTED ({total_drift}ft/10s)\033[0m")
                            trigger_kill_switch()
                            kill_engaged = True
                    
                    last_alt = curr_alt
                    if not kill_engaged:
                        print(f"[SECURE] Monitoring Trend... Current: {curr_alt}ft", end='\r')

            except: pass
        
        elif kill_engaged:
            print("\033[94m[SAFE] Failover Active. Primary Bus Isolated.\033[0m", end='\r')
        
        time.sleep(1)

if __name__ == "__main__":
    start_monitor()