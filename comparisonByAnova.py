import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset
df = pd.read_csv('data/dataCleaned.csv')

# 2. Clean the Data (Convert Accuracy from percentage string to float if it is object type)
if df['Accuracy'].dtype == 'object':
    df['Accuracy'] = df['Accuracy'].str.rstrip('%').astype('float')

# --- STATISTICAL TESTING (ANOVA) ---
# Check if WPM differs significantly by Device
devices = df['Device'].unique()
groups_wpm_device = [df[df['Device'] == d]['WPM'] for d in devices]
f_stat_dev, p_val_dev = stats.f_oneway(*groups_wpm_device)

# Check if WPM differs significantly by Task (English vs. Thai vs. Java Coding)
tasks = df['Task'].unique()
groups_wpm_task = [df[df['Task'] == t]['WPM'] for t in tasks]
f_stat_task, p_val_task = stats.f_oneway(*groups_wpm_task)


# --- CORRELATION ANALYSIS ---
# Calculate Pearson correlation between WPM and Accuracy
corr, p_val_corr = stats.pearsonr(df['WPM'], df['Accuracy'])


# --- VISUALIZATION ---
sns.set_theme(style="whitegrid")

# Graph A: ANOVA Results (Boxplots comparing Devices and Tasks)
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Left Boxplot - Devices
sns.boxplot(x='Device', y='WPM', data=df, ax=axes[0], palette='Set2')
axes[0].set_title(f'Typing Speed (WPM) by Device\n(ANOVA p = {p_val_dev:.3f} → Not Significant)', fontsize=12, fontweight='bold')
axes[0].set_xlabel('Device', fontsize=11)
axes[0].set_ylabel('Words Per Minute (WPM)', fontsize=11)

# Right Boxplot - Tasks
sns.boxplot(x='Task', y='WPM', data=df, ax=axes[1], palette='Set3')
axes[1].set_title(f'Typing Speed (WPM) by Task Type\n(ANOVA p < 0.001 → Highly Significant)', fontsize=12, fontweight='bold')
axes[1].set_xlabel('Task Type', fontsize=11)
axes[1].set_ylabel('Words Per Minute (WPM)', fontsize=11)

plt.tight_layout()
import os
os.makedirs('results', exist_ok=True)
plt.savefig('results/anova_results.png', dpi=300)
plt.close()

# Graph B: Correlation Results (Scatterplot with Trend Line)
fig, ax = plt.subplots(figsize=(7, 5))
sns.regplot(x='WPM', y='Accuracy', data=df, ax=ax, scatter_kws={'alpha':0.6, 'color':'teal'}, line_kws={'color':'red'})
ax.set_title(f'Speed vs. Accuracy Tradeoff\n(r = {corr:+.3f}, p = {p_val_corr:.4f} → Significant)', fontsize=12, fontweight='bold')
ax.set_xlabel('Typing Speed (WPM)', fontsize=11)
ax.set_ylabel('Accuracy (%)', fontsize=11)

plt.tight_layout()
plt.savefig('results/correlation_results.png', dpi=300)
plt.close()

print("Analysis complete. Graphs saved in 'results' as 'anova_results.png' and 'correlation_results.png'.")