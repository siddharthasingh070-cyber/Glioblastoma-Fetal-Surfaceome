import pandas as pd

def min_max_normalize(series):
    return ((series - series.min()) / (series.max() - series.min())) * 100

def execute_pharmacology_normalization(input_file, output_file):
    print("Loading Fetal Surfaceome curation data...")
    try:
        df = pd.read_excel(input_file, sheet_name='Initial_Surfaceome_Matrix')
    except FileNotFoundError:
        print("Error: Input data not found.")
        return

    print("Executing 3-Pillar Normalization...")
    # Pillar 1: Antigen Density (Primary GBM logFC)
    df['Norm_Density'] = min_max_normalize(df['Primary GBM_logFC'])
    
    # Pillar 2: Universality (Fetal Immune Frequency)
    df['Norm_Universality'] = min_max_normalize(df['Fetal_Immune_Frequency'])
    
    # Pillar 3: Tractability (DGIdb Score)
    df['Norm_Tractability'] = min_max_normalize(df['Druggability_Score_1_to_10'])
    
    print("Computing Composite Therapeutic Repositioning Score...")
    df['Composite_Therapeutic_Score'] = 100 + ((df['Norm_Density'] + df['Norm_Universality'] + df['Norm_Tractability']) / 3)
    
    df_prioritized = df.sort_values(by='Composite_Therapeutic_Score', ascending=False)

    print(f"Exporting prioritized targets to {output_file}...")
    df_prioritized.to_excel(output_file, index=False)
    print("Surfaceome Prioritization Complete.")

if __name__ == "__main__":
    execute_pharmacology_normalization('Supplementary_Data_S6.xlsx', 'Prioritized_Surfaceome_Targets.xlsx')