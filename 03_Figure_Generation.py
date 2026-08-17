import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
import os

def generate_figure_3(dsi_file):
    """
    Reproduces Manuscript Figure 3: Developmental Shift Index (DSI) Framework
    """
    print("Generating Figure 3: DSI Divergence...")
    try:
        df_sig = pd.read_excel(dsi_file, sheet_name='Signature_Divergence')
    except FileNotFoundError:
        print("Data file not found.")
        return

    plt.figure(figsize=(10, 8))
    sns.scatterplot(
        data=df_sig, 
        x='LGG_Score_log10P', 
        y='GBM_Score_log10P', 
        hue='Developmental_Stage', 
        palette={'Fetal/Embryonic': '#E41A1C', 'Adult/Mature': '#4DAF4A', 'Unspecified': 'gray'},
        s=60, edgecolor='black', alpha=0.8
    )
    
    max_val = max(df_sig['LGG_Score_log10P'].max(), df_sig['GBM_Score_log10P'].max())
    plt.plot([0, max_val], [0, max_val], 'k--', alpha=0.5) 
    
    plt.title('Signature Divergence: LGG vs GBM', fontsize=16, fontweight='bold')
    plt.xlabel('LGG Combined Score (-log10 P)', fontsize=12, fontweight='bold')
    plt.ylabel('GBM Combined Score (-log10 P)', fontsize=12, fontweight='bold')
    plt.grid(linestyle='--', alpha=0.5)
    plt.legend(title='Developmental Stage')
    
    os.makedirs('figures', exist_ok=True)
    plt.savefig('figures/Figure_3_Divergence.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Figure 3 generated successfully in /figures directory.")

if __name__ == "__main__":
    # Execute plotting using the formalized supplementary data
    generate_figure_3('Supplementary_Data_S3.xlsx')