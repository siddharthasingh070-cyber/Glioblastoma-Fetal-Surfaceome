import pandas as pd
import numpy as np
from scipy.stats import chi2
import os

def fishers_combined_score(score1, score2):
    scores = [s for s in [score1, score2] if s > 0]
    if not scores: return 0.0
    x2 = 2 * np.log(10) * sum(scores)
    df = 2 * len(scores)
    p_val = chi2.sf(x2, df)
    return sum(scores) if p_val == 0 else -np.log10(p_val)

def execute_dsi_pipeline(input_file, output_file):
    print("Loading transcriptomic enrichment data...")
    # Assumes loading from the provided Supplementary Data S3 format
    try:
        cohort_df = pd.read_excel(input_file, sheet_name='Cohort_DSI_Metrics')
        sig_df = pd.read_excel(input_file, sheet_name='Signature_Divergence')
    except FileNotFoundError:
        print("Error: Input data not found. Please ensure Supplementary Data files are in the directory.")
        return

    print("Calculating Baseline-Normalized DSI...")
    baseline_vol = cohort_df.loc[cohort_df['Cohort_Subtype'] == 'Primary LGG', 'Fetal_Volume_log10P'].values[0]
    cohort_df['Normalized_DSI_Percent'] = (cohort_df['Fetal_Volume_log10P'] / baseline_vol) * 100

    print("Calculating Signature Divergence (Delta DSI)...")
    sig_df['Delta_DSI'] = sig_df['GBM_Score_log10P'] - sig_df['LGG_Score_log10P']

    print(f"Exporting formalized metrics to {output_file}...")
    with pd.ExcelWriter(output_file, engine='xlsxwriter') as writer:
        cohort_df.to_excel(writer, sheet_name='Cohort_DSI_Metrics', index=False)
        sig_df.to_excel(writer, sheet_name='Signature_Divergence', index=False)
    print("DSI Pipeline Complete.")

if __name__ == "__main__":
    # Example execution utilizing the supplementary data naming convention
    execute_dsi_pipeline('Supplementary_Data_S3.xlsx', 'Processed_DSI_Output.xlsx')