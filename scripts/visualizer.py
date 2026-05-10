import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.animation import FuncAnimation
import os
import random
import numpy as np
import winsound
import pyttsx3
import time

# --- INITIALIZE COCKPIT VOICE ---
engine = pyttsx3.init()
engine.setProperty('rate', 175)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# --- UI SETTINGS ---
plt.style.use('dark_background')
fig = plt.figure(figsize=(18, 10), facecolor='#000000')
gs = gridspec.GridSpec(6, 12, figure=fig)

WAS_HACKED = False

# Layout Panels
ax_header = fig.add_subplot(gs[0, :])          
ax_recon  = fig.add_subplot(gs[1:4, 0:2])      
ax_main   = fig.add_subplot(gs[1:4, 2:10])     
ax_payload = fig.add_subplot(gs[1:4, 10:12])   
ax_term   = fig.add_subplot(gs[4:6, 0:9])      
ax_radar  = fig.add_subplot(gs[4:6, 9:12], projection='polar')

def update(frame):
    global WAS_HACKED
    kill_signal = 'data/kill_switch.signal'
    is_hacked = os.path.exists(kill_signal)
    active_file = 'data/backup_nav.csv' if is_hacked else 'data/live_traffic.csv'
    
    # PAF Colors: Dark Green and White
    paf_green = '#006600'
    theme_color = '#00FFFF' if is_hacked else '#39FF14' 
    alert_color = '#FF3131' 

    # --- AUDIO EVENT TRIGGER ---
    if is_hacked and not WAS_HACKED:
        winsound.Beep(3500, 200)
        speak("Warning. Electronic Strike Neutralized. JF-17 switching to Secure Bus.")
        WAS_HACKED = True
    elif not is_hacked and WAS_HACKED:
        WAS_HACKED = False

    for ax in [ax_header, ax_recon, ax_main, ax_payload, ax_term, ax_radar]:
        ax.clear()

    if os.path.exists(active_file):
        try:
            df = pd.read_csv(active_file)
            if not df.empty:
                df_plot = df.tail(60)
                y = df_plot['Altitude_FT']
                x = range(len(y))

                # --- 1. MAIN HUD (JF-17 IMAGE & GRAPH) ---
                # Fixed scaling to prevent 'flat' lines
                ax_main.set_ylim(y.min() - 50, y.max() + 50)
                ax_main.plot(x, y, color=theme_color, lw=2, alpha=0.9)
                ax_main.fill_between(x, y, color=theme_color, alpha=0.05)
                
                # ASCII JF-17 Representation inside the HUD
                ax_main.text(0.95, 0.9, "   --|--\n  ---*---\n    / \\", 
                             transform=ax_main.transAxes, color='white', ha='right', size=12)
                ax_main.text(0.02, 0.9, f"JF-17 THUNDER // BLK III\nALTITUDE: {y.iloc[-1]:.0f} FT", 
                             color=theme_color, fontfamily='Consolas', fontweight='bold')

                # --- 2. RECON (PAKISTAN FLAG STYLE) ---
                # Visual representation of flag colors
                ax_recon.axvspan(0, 0.3, color='white', alpha=0.2)
                ax_recon.axvspan(0.3, 1, color=paf_green, alpha=0.3)
                recon_txt = [f"PK_NODE_{random.randint(10,99)}", "PORT: 8080", "STAT: SCANNING", "LOC: LAHORE_HQ"]
                for i, t in enumerate(recon_txt):
                    ax_recon.text(0.1, 0.8-(i*0.15), t, color='white', fontfamily='Consolas', size=10)

                # --- 3. PAYLOAD (RESOURCE USAGE) ---
                ax_payload.bar(['RAM', 'CPU'], [random.randint(40,55), random.randint(30,45)], color=theme_color)
                ax_payload.set_ylim(0, 100)

                # --- 4. TERMINAL (LOGS) ---
                logs = [f"[{time.strftime('%H:%M:%S')}] RECV_PACKET_0{random.randint(1,9)}",
                        f">> DATA_INTEGRITY: {'VERIFIED' if is_hacked else 'CHECKING'}",
                        f">> SOURCE_ID: PAF_AVIONICS_NET"]
                for i, l in enumerate(logs):
                    ax_term.text(0.02, 0.8-(i*0.2), l, color='white', fontfamily='Consolas')

                # --- 5. HEADER (PAKISTAN FLAG & ALERT) ---
                # Creating a horizontal Pakistan Flag in the header background
                ax_header.axvspan(0, 0.05, color='white') # White strip
                ax_header.axvspan(0.05, 1, color=paf_green) # Green field
                status = "!!! CRITICAL_FAILOVER: ATTACK_ISOLATED !!!" if is_hacked else "JF-17 SENTINEL // SYSTEM_SAFE"
                ax_header.text(0.5, 0.5, status, color='white', ha='center', va='center', fontsize=20, weight='bold')

                # --- 6. RADAR SWEEP ---
                sweep = (frame % 50) * (2 * np.pi / 50)
                ax_radar.bar(sweep, 1, width=0.2, color=theme_color, alpha=0.3)

        except: pass

    # Border Styling
    for ax in [ax_header, ax_recon, ax_main, ax_payload, ax_term, ax_radar]:
        ax.set_xticks([]); ax.set_yticks([])
        for spine in ax.spines.values(): spine.set_edgecolor(theme_color); spine.set_alpha(0.3)

ani = FuncAnimation(fig, update, interval=100, cache_frame_data=False)
plt.tight_layout()
plt.show()