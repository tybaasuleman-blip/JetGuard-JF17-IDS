import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_report():
    vault = 'data/black_box_vault.csv'
    if os.path.exists(vault):
        df = pd.read_csv(vault)
        
        plt.figure(figsize=(10, 5))
        sns.countplot(x='Severity', data=df, palette='Reds_r')
        plt.title("JF-17 Cyber-Forensics: Total Attacks Neutralized")
        plt.savefig('reports/attack_summary.png')
        print("Forensic Report Generated in /reports folder.")
    else:
        print("No attacks detected yet. Pilot is safe.")

if __name__ == "__main__":
    import os
    generate_report()