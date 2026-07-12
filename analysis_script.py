# main script
import comparison_and_visualization

## comparison and graph visualization
comparison_and_visualization.generate_all_plots()

## run ANOVA comparison and visualization
print("\n--- Running ANOVA and Correlation Analysis ---")
with open("comparisonByAnova", "r", encoding="utf-8") as f:
    exec(f.read(), globals())