# =============================================================================
# TITANIC DATASET - EXPLORATORY DATA ANALYSIS (EDA)
# CodeAlpha Data Analytics Internship - Task 2
# Author  : [Your Name]
# Dataset : Titanic (Seaborn built-in)
# =============================================================================
# EXPLANATION (Telugu-English):
#   Ee file mana entire EDA project chestuundi.
#   Prathi section ki comments unnaayi - challa easy ga artham avutundi!
# =============================================================================

# -----------------------------------------------------------
# SECTION 0: LIBRARY IMPORTS
# -----------------------------------------------------------
# "Libraries" ante ready-made tools. Vati valla mana pani takkuva avutundi.

import sys                          # System-level settings kosam (encoding fix)
import os                           # Folder/file operations kosam
import warnings                     # Warning messages hide cheyyadaniki
import numpy as np                  # Numbers & math operations kosam
import pandas as pd                 # Data tables (DataFrames) handle cheyyadaniki
import matplotlib.pyplot as plt     # Graphs & charts draw cheyyadaniki
import matplotlib.gridspec as gridspec  # Complex multi-panel layouts kosam
import seaborn as sns               # Beautiful statistical charts kosam

# Windows terminal lo Telugu/special characters show avvakapovadam fix:
sys.stdout.reconfigure(encoding='utf-8')

# Unnecessary warning messages display avvakapovadam:
warnings.filterwarnings("ignore")

# =============================================================================
# SECTION 1: VISUAL STYLE SETUP
# =============================================================================
# Professional dark theme setup - charts chala beautiful ga vasstayi!

plt.rcParams.update({
    "figure.facecolor" : "#0d1117",   # Chart background - dark black
    "axes.facecolor"   : "#161b22",   # Plot area background
    "axes.edgecolor"   : "#30363d",   # Plot border color
    "axes.labelcolor"  : "#c9d1d9",   # Axis label color
    "axes.titlecolor"  : "#ffffff",   # Chart title color
    "axes.titlesize"   : 14,          # Title font size
    "axes.labelsize"   : 11,          # Label font size
    "xtick.color"      : "#8b949e",   # X-axis tick color
    "ytick.color"      : "#8b949e",   # Y-axis tick color
    "text.color"       : "#c9d1d9",   # General text color
    "grid.color"       : "#21262d",   # Gridline color
    "grid.linestyle"   : "--",        # Gridline style (dashed)
    "grid.alpha"       : 0.5,         # Gridline transparency
    "legend.facecolor" : "#161b22",   # Legend background
    "legend.edgecolor" : "#30363d",   # Legend border
})

# Color palette - charts lo use avutaamu:
COLORS = ["#7c3aed", "#06b6d4", "#f59e0b", "#10b981", "#ef4444", "#ec4899", "#f97316"]
sns.set_palette(COLORS)

# Visualizations save avvadam kosam output folder:
VIZ_DIR = os.path.join(os.path.dirname(__file__), "..", "visualizations")
os.makedirs(VIZ_DIR, exist_ok=True)  # Folder lekapothe create chestuundi

def save_figure(fig, filename):
    """
    Figure ni file ga save cheyyadaniki helper function.
    fig      = matplotlib figure object
    filename = save cheyyadaniki file name
    """
    path = os.path.join(VIZ_DIR, filename)
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    print(f"  [SAVED] --> visualizations/{filename}")
    plt.show()
    plt.close(fig)

def print_header(text):
    """Section header print cheyyadaniki - terminal output clean ga untundi."""
    line = "=" * 65
    print(f"\n{line}\n  {text}\n{line}\n")

# =============================================================================
# SECTION 2: LOAD THE DATASET
# =============================================================================
print_header("STEP 1: LOADING THE TITANIC DATASET")

# Seaborn lo built-in ga Titanic dataset untundi - internet tho load avutundi
# Oka sari load chesaka local CSV ga save chestaam - always work avutundi
df = sns.load_dataset("titanic")

# Data ni local CSV ga save chestaam (GitHub lo upload kosam):
csv_path = os.path.join(os.path.dirname(__file__), "..", "data", "titanic.csv")
df.to_csv(csv_path, index=False)
print("  Dataset loaded from Seaborn!")
print(f"  CSV saved --> data/titanic.csv")

# =============================================================================
# SECTION 3: BASIC DATA EXPLORATION (STRUCTURE)
# =============================================================================
print_header("STEP 2: EXPLORING DATA STRUCTURE")

# 3.1 Shape - ఎన్ని rows, ఎన్ని columns ఉన్నాయి?
rows, cols = df.shape
print(f"  Dataset Shape   : {rows} rows x {cols} columns")
print(f"  Total Entries   : {rows} passengers\n")

# 3.2 Column names and data types:
print("  COLUMN INFORMATION:")
print("  " + "-" * 50)
print(f"  {'Column':<15} {'Data Type':<15} {'Non-Null Count':<15}")
print("  " + "-" * 50)
for col in df.columns:
    dtype    = str(df[col].dtype)
    non_null = df[col].notna().sum()
    print(f"  {col:<15} {dtype:<15} {non_null:<15}")

# 3.3 First 5 rows - data ela untundho చూద్దాం:
print("\n  FIRST 5 ROWS OF DATA:")
print(df.head().to_string())

# 3.4 Last 5 rows:
print("\n  LAST 5 ROWS OF DATA:")
print(df.tail().to_string())

# 3.5 Column categories:
num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
cat_cols = df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()
print(f"\n  Numerical Columns ({len(num_cols)}) : {num_cols}")
print(f"  Categorical Columns ({len(cat_cols)}): {cat_cols}")

# =============================================================================
# SECTION 4: MISSING VALUES & DUPLICATES
# =============================================================================
print_header("STEP 3: MISSING VALUES & DUPLICATES")

# 4.1 Missing values count:
missing      = df.isnull().sum()
missing_pct  = (missing / len(df) * 100).round(2)
missing_df   = pd.DataFrame({
    "Missing Count"  : missing,
    "Missing %"      : missing_pct
}).sort_values("Missing %", ascending=False)

print("  MISSING VALUE ANALYSIS:")
print("  " + "-" * 40)
print(missing_df[missing_df["Missing Count"] > 0].to_string())

# 4.2 Duplicate rows:
dupes = df.duplicated().sum()
print(f"\n  Duplicate Rows  : {dupes}")

# 4.3 Visualize missing values:
missing_plot = missing_df[missing_df["Missing Count"] > 0].copy()

fig, axes = plt.subplots(1, 2, figsize=(14, 5), facecolor="#0d1117")
fig.suptitle("Missing Value Analysis - Titanic Dataset",
             fontsize=16, color="#ffffff", fontweight="bold", y=1.02)

# Bar chart - missing %:
ax = axes[0]
ax.set_facecolor("#161b22")
bars = ax.barh(missing_plot.index, missing_plot["Missing %"],
               color=COLORS[:len(missing_plot)], edgecolor="#0d1117", height=0.5)
for bar, val in zip(bars, missing_plot["Missing %"]):
    ax.text(val + 0.5, bar.get_y() + bar.get_height() / 2,
            f"{val:.1f}%", va="center", color="#ffffff", fontsize=10, fontweight="bold")
ax.axvline(20, color="#ef4444", linestyle="--", linewidth=1.5, alpha=0.8, label="20% threshold")
ax.set_xlabel("Missing Value Percentage (%)")
ax.set_title("Columns with Missing Values", color="#ffffff")
ax.legend()
ax.grid(axis="x", alpha=0.4)

# Heatmap of nulls:
ax2 = axes[1]
ax2.set_facecolor("#161b22")
null_matrix = df[missing_plot.index].isnull().astype(int)
im = ax2.imshow(null_matrix.T, aspect="auto", cmap="RdYlGn_r",
                interpolation="nearest", vmin=0, vmax=1)
ax2.set_yticks(range(len(missing_plot.index)))
ax2.set_yticklabels(missing_plot.index, color="#c9d1d9", fontsize=9)
ax2.set_xlabel("Passenger Index", color="#c9d1d9")
ax2.set_title("Null Pattern Heatmap\n(Green=Present, Red=Missing)", color="#ffffff")
plt.colorbar(im, ax=ax2, fraction=0.046)

plt.tight_layout()
save_figure(fig, "01_missing_values.png")

# 4.4 Handle missing values:
df["age"].fillna(df["age"].median(), inplace=True)
df["embarked"].fillna(df["embarked"].mode()[0], inplace=True)
df["embark_town"].fillna(df["embark_town"].mode()[0], inplace=True)
df.drop(columns=["deck"], inplace=True, errors="ignore")  # 77% missing - drop
print("\n  AFTER CLEANING:")
print(f"  Missing values remaining : {df.isnull().sum().sum()}")
print(f"  Final shape              : {df.shape}")

# =============================================================================
# SECTION 5: DESCRIPTIVE STATISTICS
# =============================================================================
print_header("STEP 4: DESCRIPTIVE STATISTICS")

print("  NUMERICAL COLUMNS - Summary Statistics:")
print(df.describe().round(2).to_string())

print("\n  CATEGORICAL COLUMNS - Value Counts:")
for col in ["sex", "pclass", "embarked", "survived"]:
    print(f"\n  [{col.upper()}]")
    print(df[col].value_counts().to_string())
    print(f"  Unique values: {df[col].nunique()}")

# =============================================================================
# SECTION 6: MEANINGFUL QUESTIONS (Hypothesis Setup)
# =============================================================================
print_header("STEP 5: MEANINGFUL QUESTIONS ABOUT THE DATA")

questions = [
    ("Q1", "Did gender affect survival? (Women/Children first rule)"),
    ("Q2", "Did passenger class (rich vs poor) affect survival?"),
    ("Q3", "Did age play a role? Were children saved first?"),
    ("Q4", "Did family size affect chances of survival?"),
    ("Q5", "Did ticket fare correlate with survival?"),
    ("Q6", "Did port of embarkation matter?"),
    ("Q7", "Were there anomalies in fare or age distributions?"),
]
for q, text in questions:
    print(f"  {q}: {text}")

# =============================================================================
# SECTION 7: UNIVARIATE ANALYSIS
# =============================================================================
print_header("STEP 6: UNIVARIATE ANALYSIS")

# 7.1 Numerical distributions:
num_plot_cols = ["age", "fare", "sibsp", "parch"]
fig = plt.figure(figsize=(18, 10), facecolor="#0d1117")
fig.suptitle("Univariate Analysis - Numerical Features",
             fontsize=17, color="#ffffff", fontweight="bold")
gs = gridspec.GridSpec(2, 4, figure=fig, hspace=0.55, wspace=0.38)

for i, col in enumerate(num_plot_cols):
    color = COLORS[i % len(COLORS)]
    data  = df[col].dropna()

    # Histogram + KDE:
    ax_h = fig.add_subplot(gs[0, i])
    ax_h.set_facecolor("#161b22")
    ax_h.hist(data, bins=28, color=color, alpha=0.75, edgecolor="#0d1117", density=True)
    data.plot.kde(ax=ax_h, color="#ffffff", linewidth=2)
    ax_h.set_title(f"{col.capitalize()} - Distribution", color="#ffffff", fontsize=11)
    ax_h.set_xlabel("")
    median_val = data.median()
    ax_h.axvline(median_val, color="#f59e0b", linewidth=1.5,
                 linestyle="--", label=f"Median: {median_val:.1f}")
    ax_h.legend(fontsize=8)

    # Box plot:
    ax_b = fig.add_subplot(gs[1, i])
    ax_b.set_facecolor("#161b22")
    ax_b.boxplot(data, vert=True, patch_artist=True,
                 boxprops=dict(facecolor=color, alpha=0.7, color="#ffffff"),
                 whiskerprops=dict(color="#8b949e", linewidth=1.5),
                 capprops=dict(color="#8b949e", linewidth=1.5),
                 medianprops=dict(color="#ffffff", linewidth=2.5),
                 flierprops=dict(marker="o", markerfacecolor=color,
                                 markersize=4, alpha=0.5, markeredgewidth=0))
    ax_b.set_title(f"{col.capitalize()} - Box Plot", color="#ffffff", fontsize=11)
    ax_b.set_xticklabels([col])
    ax_b.tick_params(colors="#8b949e")

plt.tight_layout()
save_figure(fig, "02_univariate_numerical.png")

# 7.2 Categorical distributions:
cat_plot_cols = ["sex", "pclass", "embarked"]
fig, axes = plt.subplots(1, 3, figsize=(16, 5), facecolor="#0d1117")
fig.suptitle("Univariate Analysis - Categorical Features",
             fontsize=16, color="#ffffff", fontweight="bold")

for ax, col, color_list in zip(axes, cat_plot_cols,
                                [COLORS[:2], COLORS[:3], COLORS[:3]]):
    ax.set_facecolor("#161b22")
    counts = df[col].value_counts()
    bars   = ax.bar(counts.index.astype(str), counts.values,
                    color=color_list, edgecolor="#0d1117", width=0.55)
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5,
                f"{int(bar.get_height())}", ha="center", color="#ffffff", fontsize=11,
                fontweight="bold")
    ax.set_title(f"{col.capitalize()} - Count", color="#ffffff")
    ax.set_xlabel(col)
    ax.set_ylabel("Count")
    ax.grid(axis="y", alpha=0.4)
    total = counts.sum()
    ax.set_ylim(0, counts.max() * 1.2)
    pcts  = [f"{v/total*100:.1f}%" for v in counts.values]
    ax.set_xticklabels([f"{x}\n({p})" for x, p in zip(counts.index.astype(str), pcts)])

plt.tight_layout()
save_figure(fig, "03_univariate_categorical.png")

# =============================================================================
# SECTION 8: BIVARIATE ANALYSIS
# =============================================================================
print_header("STEP 7: BIVARIATE ANALYSIS (Survival vs Other Features)")

fig, axes = plt.subplots(2, 3, figsize=(18, 11), facecolor="#0d1117")
fig.suptitle("Bivariate Analysis - Survival vs All Key Features",
             fontsize=17, color="#ffffff", fontweight="bold")

# Q1 - Survival by Gender:
ax = axes[0, 0]
ax.set_facecolor("#161b22")
surv_sex = df.groupby("sex")["survived"].mean() * 100
colors_gender = [COLORS[4] if g == "male" else COLORS[5] for g in surv_sex.index]
bars = ax.bar(surv_sex.index, surv_sex.values, color=colors_gender,
              edgecolor="#0d1117", width=0.45)
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5,
            f"{bar.get_height():.1f}%", ha="center", color="#ffffff",
            fontsize=13, fontweight="bold")
ax.set_title("Q1: Survival Rate by Gender", color="#ffffff")
ax.set_ylabel("Survival Rate (%)")
ax.set_ylim(0, 100)
ax.grid(axis="y", alpha=0.4)

# Q2 - Survival by Passenger Class:
ax = axes[0, 1]
ax.set_facecolor("#161b22")
surv_cls = df.groupby("pclass")["survived"].mean() * 100
bars = ax.bar([f"Class {c}" for c in surv_cls.index], surv_cls.values,
              color=COLORS[:3], edgecolor="#0d1117", width=0.5)
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5,
            f"{bar.get_height():.1f}%", ha="center", color="#ffffff",
            fontsize=13, fontweight="bold")
ax.set_title("Q2: Survival Rate by Passenger Class", color="#ffffff")
ax.set_ylabel("Survival Rate (%)")
ax.set_ylim(0, 100)
ax.grid(axis="y", alpha=0.4)

# Q3 - Age Distribution by Survival:
ax = axes[0, 2]
ax.set_facecolor("#161b22")
for surv, label, color in [(0, "Did Not Survive", COLORS[4]),
                            (1, "Survived",        COLORS[3])]:
    ax.hist(df[df["survived"] == surv]["age"], bins=22,
            alpha=0.65, label=label, color=color,
            edgecolor="#0d1117", density=True)
ax.set_title("Q3: Age Distribution by Survival", color="#ffffff")
ax.set_xlabel("Age (years)")
ax.set_ylabel("Density")
ax.legend()
ax.grid(alpha=0.3)

# Q4 - Family Size vs Survival:
ax = axes[1, 0]
ax.set_facecolor("#161b22")
df["family_size"] = df["sibsp"] + df["parch"] + 1
fam_surv = df.groupby("family_size")["survived"].mean() * 100
fam_cnt  = df["family_size"].value_counts().sort_index()
ax.plot(fam_surv.index, fam_surv.values, "o-",
        color=COLORS[2], linewidth=2.5, markersize=9,
        markerfacecolor="#ffffff", markeredgecolor=COLORS[2], markeredgewidth=2)
ax.fill_between(fam_surv.index, fam_surv.values, alpha=0.15, color=COLORS[2])
for x, y in zip(fam_surv.index, fam_surv.values):
    ax.annotate(f"{y:.0f}%", (x, y), textcoords="offset points",
                xytext=(0, 10), ha="center", color="#ffffff", fontsize=9)
ax.set_title("Q4: Survival Rate by Family Size", color="#ffffff")
ax.set_xlabel("Family Size (1 = Travelling Alone)")
ax.set_ylabel("Survival Rate (%)")
ax.set_ylim(0, 100)
ax.grid(alpha=0.3)

# Q5 - Fare vs Survival (Box plot):
ax = axes[1, 1]
ax.set_facecolor("#161b22")
data_no  = df[df["survived"] == 0]["fare"]
data_yes = df[df["survived"] == 1]["fare"]
bp = ax.boxplot([data_no, data_yes], patch_artist=True,
                labels=["Not Survived", "Survived"],
                boxprops=dict(alpha=0.75, color="#ffffff"),
                whiskerprops=dict(color="#8b949e", linewidth=1.5),
                capprops=dict(color="#8b949e", linewidth=1.5),
                medianprops=dict(color="#ffffff", linewidth=2.5),
                flierprops=dict(marker="o", markersize=3, alpha=0.4,
                                markeredgewidth=0))
bp["boxes"][0].set_facecolor(COLORS[4])
bp["boxes"][1].set_facecolor(COLORS[3])
ax.set_title("Q5: Fare Distribution by Survival", color="#ffffff")
ax.set_ylabel("Fare (GBP)")
ax.grid(axis="y", alpha=0.4)

# Q6 - Port of Embarkation vs Survival:
ax = axes[1, 2]
ax.set_facecolor("#161b22")
port_surv = df.groupby("embarked")["survived"].mean() * 100
port_map  = {"C": "Cherbourg (C)", "Q": "Queenstown (Q)", "S": "Southampton (S)"}
bars = ax.bar([port_map.get(p, p) for p in port_surv.index],
              port_surv.values, color=COLORS[:3], edgecolor="#0d1117", width=0.5)
for bar in bars:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5,
            f"{bar.get_height():.1f}%", ha="center", color="#ffffff",
            fontsize=12, fontweight="bold")
ax.set_title("Q6: Survival Rate by Embarkation Port", color="#ffffff")
ax.set_ylabel("Survival Rate (%)")
ax.set_ylim(0, 85)
ax.grid(axis="y", alpha=0.4)

plt.tight_layout()
save_figure(fig, "04_bivariate_analysis.png")

# =============================================================================
# SECTION 9: CORRELATION ANALYSIS
# =============================================================================
print_header("STEP 8: CORRELATION ANALYSIS")

corr_cols = ["survived", "pclass", "age", "sibsp", "parch", "fare", "family_size"]
corr = df[corr_cols].corr()

print("  CORRELATION MATRIX:")
print(corr.round(3).to_string())

fig, axes = plt.subplots(1, 2, figsize=(16, 6), facecolor="#0d1117")
fig.suptitle("Correlation Analysis - Titanic Dataset",
             fontsize=16, color="#ffffff", fontweight="bold")

# Full heatmap:
ax = axes[0]
ax.set_facecolor("#161b22")
cmap = sns.diverging_palette(265, 10, as_cmap=True)
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, cmap=cmap, vmax=1, vmin=-1, center=0,
            annot=True, fmt=".2f", linewidths=0.5, linecolor="#0d1117",
            ax=ax, cbar_kws={"shrink": 0.8},
            annot_kws={"color": "#ffffff", "size": 9})
ax.set_title("Correlation Heatmap (Lower Triangle)", color="#ffffff")
ax.set_xticklabels(ax.get_xticklabels(), color="#c9d1d9", rotation=35, ha="right")
ax.set_yticklabels(ax.get_yticklabels(), color="#c9d1d9", rotation=0)

# Survival correlation bar:
ax2 = axes[1]
ax2.set_facecolor("#161b22")
surv_corr = corr["survived"].drop("survived").sort_values()
bar_colors = [COLORS[4] if v < 0 else COLORS[3] for v in surv_corr.values]
bars = ax2.barh(surv_corr.index, surv_corr.values,
                color=bar_colors, edgecolor="#0d1117", height=0.55)
for bar, val in zip(bars, surv_corr.values):
    x_pos = val + 0.01 if val >= 0 else val - 0.01
    ha = "left" if val >= 0 else "right"
    ax2.text(x_pos, bar.get_y() + bar.get_height() / 2,
             f"{val:+.3f}", va="center", ha=ha, color="#ffffff", fontsize=10)
ax2.axvline(0, color="#ffffff", linewidth=0.8, alpha=0.5)
ax2.set_title("Correlation with Survival\n(Green=Positive, Red=Negative)", color="#ffffff")
ax2.set_xlabel("Pearson Correlation Coefficient")
ax2.grid(axis="x", alpha=0.4)

plt.tight_layout()
save_figure(fig, "05_correlation_analysis.png")

# =============================================================================
# SECTION 10: OUTLIER DETECTION
# =============================================================================
print_header("STEP 9: OUTLIER DETECTION (IQR Method)")

def iqr_outliers(series):
    """IQR method tho outliers detect cheyyatam."""
    Q1   = series.quantile(0.25)
    Q3   = series.quantile(0.75)
    IQR  = Q3 - Q1
    low  = Q1 - 1.5 * IQR
    high = Q3 + 1.5 * IQR
    outs = series[(series < low) | (series > high)]
    return Q1, Q3, IQR, low, high, outs

print(f"  {'Column':<12} {'Q1':>8} {'Q3':>8} {'IQR':>8} {'Lower':>9} "
      f"{'Upper':>9} {'Outliers':>9} {'% Total':>9}")
print("  " + "-" * 75)
outlier_data = {}
for col in ["age", "fare", "sibsp", "parch"]:
    Q1, Q3, IQR, lo, hi, outs = iqr_outliers(df[col].dropna())
    pct = len(outs) / len(df) * 100
    outlier_data[col] = outs
    print(f"  {col:<12} {Q1:>8.2f} {Q3:>8.2f} {IQR:>8.2f} "
          f"{lo:>9.2f} {hi:>9.2f} {len(outs):>9} {pct:>8.1f}%")

# Visualize outliers:
fig, axes = plt.subplots(2, 2, figsize=(14, 10), facecolor="#0d1117")
fig.suptitle("Outlier Detection - IQR Method",
             fontsize=16, color="#ffffff", fontweight="bold")

for ax, col, color in zip(axes.flatten(), ["age", "fare", "sibsp", "parch"], COLORS):
    ax.set_facecolor("#161b22")
    data = df[col].dropna()
    ax.boxplot(data, vert=True, patch_artist=True,
               boxprops=dict(facecolor=color, alpha=0.7, color="#ffffff"),
               whiskerprops=dict(color="#8b949e", linewidth=1.8),
               capprops=dict(color="#8b949e", linewidth=1.8),
               medianprops=dict(color="#ffffff", linewidth=2.5),
               flierprops=dict(marker="o", markerfacecolor=COLORS[4],
                               markersize=5, alpha=0.6, markeredgewidth=0))
    Q1, Q3, IQR, lo, hi, outs = iqr_outliers(data)
    ax.set_title(
        f"{col.capitalize()}\nOutliers: {len(outs)} ({len(outs)/len(df)*100:.1f}%)",
        color="#ffffff", fontsize=11)
    ax.set_xticklabels([col])
    ax.tick_params(colors="#8b949e")
    ax.set_ylabel("Value")
    ax.grid(axis="y", alpha=0.35)

plt.tight_layout()
save_figure(fig, "06_outlier_detection.png")

# =============================================================================
# SECTION 11: HYPOTHESIS TESTING (Chi-Square Test)
# =============================================================================
print_header("STEP 10: HYPOTHESIS TESTING")

from scipy import stats   # Statistical tests library

print("  HYPOTHESIS 1: Gender vs Survival")
print("  -" * 30)
print("  H0 (Null Hypothesis)      : Gender does NOT affect survival.")
print("  H1 (Alternate Hypothesis) : Gender DOES affect survival.")
print()

# Contingency table - Gender x Survival cross-tab:
ct = pd.crosstab(df["sex"], df["survived"])
print("  Contingency Table (Sex vs Survived):")
print(ct.to_string())

chi2, p_val, dof, expected = stats.chi2_contingency(ct)
alpha = 0.05

print(f"\n  Chi-Square Statistic : {chi2:.4f}")
print(f"  Degrees of Freedom   : {dof}")
print(f"  P-Value              : {p_val:.6f}")
print(f"  Significance Level   : {alpha}")
print()
if p_val < alpha:
    print("  RESULT: p-value < 0.05 --> Reject H0!")
    print("  CONCLUSION: Gender SIGNIFICANTLY affects survival.")
    print("  (Women had much higher survival rates than men.)")
else:
    print("  RESULT: p-value >= 0.05 --> Fail to Reject H0.")
    print("  CONCLUSION: No significant difference found.")

# Visualize Chi-Square:
fig, axes = plt.subplots(1, 2, figsize=(14, 5), facecolor="#0d1117")
fig.suptitle("Hypothesis Test: Gender vs Survival (Chi-Square Test)",
             fontsize=15, color="#ffffff", fontweight="bold")

ax = axes[0]
ax.set_facecolor("#161b22")
ct_pct = ct.div(ct.sum(axis=1), axis=0) * 100
ct_pct.columns = ["Not Survived", "Survived"]
x     = np.arange(len(ct_pct.index))
width = 0.35
ax.bar(x - width/2, ct_pct["Not Survived"], width,
       label="Not Survived", color=COLORS[4], alpha=0.85)
ax.bar(x + width/2, ct_pct["Survived"],     width,
       label="Survived",     color=COLORS[3], alpha=0.85)
ax.set_xticks(x)
ax.set_xticklabels(ct_pct.index)
ax.set_title("Survival Rate by Gender (%)", color="#ffffff")
ax.set_ylabel("Percentage (%)")
ax.legend()
ax.grid(axis="y", alpha=0.4)
for i, row in enumerate(ct_pct.itertuples()):
    ax.text(i - width/2, row._1 + 1, f"{row._1:.1f}%",
            ha="center", color="#ffffff", fontsize=10, fontweight="bold")
    ax.text(i + width/2, row._2 + 1, f"{row._2:.1f}%",
            ha="center", color="#ffffff", fontsize=10, fontweight="bold")

ax2 = axes[1]
ax2.set_facecolor("#161b22")
result_text = (
    f"Chi-Square Test Result\n"
    f"{'─' * 30}\n"
    f"Chi2 = {chi2:.2f}\n"
    f"p-value = {p_val:.2e}\n"
    f"Degrees of Freedom = {dof}\n\n"
    f"Since p = {p_val:.2e} < 0.05,\n"
    f"we REJECT the null hypothesis.\n\n"
    f"CONCLUSION:\nGender significantly affects\n"
    f"survival probability on Titanic.\n\n"
    f"Women survived at {df[df['sex']=='female']['survived'].mean()*100:.1f}%\n"
    f"Men survived at   {df[df['sex']=='male']['survived'].mean()*100:.1f}%"
)
ax2.text(0.5, 0.5, result_text, transform=ax2.transAxes,
         ha="center", va="center", color="#c9d1d9", fontsize=11,
         fontfamily="monospace",
         bbox=dict(boxstyle="round,pad=0.8", facecolor="#21262d",
                   edgecolor=COLORS[3], linewidth=2))
ax2.set_title("Statistical Result", color="#ffffff")
ax2.axis("off")

plt.tight_layout()
save_figure(fig, "07_hypothesis_test.png")

# =============================================================================
# SECTION 12: COMPREHENSIVE EDA DASHBOARD
# =============================================================================
print_header("STEP 11: FINAL EDA DASHBOARD")

fig = plt.figure(figsize=(22, 15), facecolor="#0d1117")
fig.suptitle("Titanic EDA - Complete Dashboard  |  CodeAlpha Internship",
             fontsize=20, color="#ffffff", fontweight="bold", y=0.98)

gs = gridspec.GridSpec(3, 4, figure=fig, hspace=0.6, wspace=0.42)

# Panel 1 - Survival Overall:
ax1 = fig.add_subplot(gs[0, 0])
ax1.set_facecolor("#161b22")
surv_counts = df["survived"].value_counts()
wedges, texts, autotexts = ax1.pie(
    surv_counts, labels=["Not Survived", "Survived"],
    autopct="%1.1f%%", colors=[COLORS[4], COLORS[3]],
    startangle=90, pctdistance=0.75,
    wedgeprops=dict(edgecolor="#0d1117", linewidth=2.5))
for t in texts + autotexts:
    t.set_color("#ffffff")
    t.set_fontsize(9)
ax1.set_title("Overall Survival", color="#ffffff", fontsize=11)

# Panel 2 - Gender x Class heatmap:
ax2 = fig.add_subplot(gs[0, 1])
ax2.set_facecolor("#161b22")
pivot = df.pivot_table("survived", index="sex", columns="pclass", aggfunc="mean") * 100
sns.heatmap(pivot, annot=True, fmt=".1f", cmap="YlOrRd",
            ax=ax2, cbar=False, linewidths=0.5, linecolor="#0d1117",
            annot_kws={"color": "#000000", "size": 11, "fontweight": "bold"})
ax2.set_title("Survival % (Gender x Class)", color="#ffffff", fontsize=11)
ax2.set_xticklabels([f"Class {c}" for c in pivot.columns], color="#c9d1d9")
ax2.set_yticklabels(pivot.index, color="#c9d1d9", rotation=0)

# Panel 3 - Age histogram by class:
ax3 = fig.add_subplot(gs[0, 2:])
ax3.set_facecolor("#161b22")
for cls, color in zip([1, 2, 3], COLORS[:3]):
    df[df["pclass"] == cls]["age"].plot.kde(ax=ax3, label=f"Class {cls}",
                                             color=color, linewidth=2.2)
ax3.set_title("Age Distribution by Passenger Class", color="#ffffff", fontsize=11)
ax3.set_xlabel("Age (years)")
ax3.legend()
ax3.grid(alpha=0.3)

# Panel 4 - Fare distribution (log scale):
ax4 = fig.add_subplot(gs[1, 0:2])
ax4.set_facecolor("#161b22")
for surv, label, color in [(0, "Not Survived", COLORS[4]), (1, "Survived", COLORS[3])]:
    ax4.hist(np.log1p(df[df["survived"] == surv]["fare"]), bins=22,
             alpha=0.65, label=label, color=color, edgecolor="#0d1117", density=True)
ax4.set_title("Fare Distribution by Survival (Log Scale)", color="#ffffff", fontsize=11)
ax4.set_xlabel("log(Fare + 1)")
ax4.legend()
ax4.grid(alpha=0.3)

# Panel 5 - Family size survival:
ax5 = fig.add_subplot(gs[1, 2:])
ax5.set_facecolor("#161b22")
fam = df.groupby("family_size")["survived"].mean() * 100
ax5.plot(fam.index, fam.values, "o-", color=COLORS[2],
         linewidth=2.5, markersize=9, markerfacecolor="#ffffff",
         markeredgecolor=COLORS[2], markeredgewidth=2.5)
ax5.fill_between(fam.index, fam.values, alpha=0.15, color=COLORS[2])
ax5.set_title("Survival Rate vs Family Size", color="#ffffff", fontsize=11)
ax5.set_xlabel("Family Size (1 = alone)")
ax5.set_ylabel("Survival Rate (%)")
ax5.set_ylim(0, 100)
ax5.grid(alpha=0.3)

# Panel 6 - Scatter: Age vs Fare (coloured by survival):
ax6 = fig.add_subplot(gs[2, 0:2])
ax6.set_facecolor("#161b22")
sc = ax6.scatter(df["age"], df["fare"],
                 c=df["survived"], cmap="plasma",
                 alpha=0.55, s=35, edgecolors="none")
cbar = plt.colorbar(sc, ax=ax6)
cbar.set_label("Survived (0=No, 1=Yes)", color="#c9d1d9", fontsize=9)
cbar.ax.yaxis.set_tick_params(color="#c9d1d9")
plt.setp(plt.getp(cbar.ax.axes, "yticklabels"), color="#c9d1d9")
ax6.set_title("Age vs Fare (Coloured by Survival)", color="#ffffff", fontsize=11)
ax6.set_xlabel("Age (years)")
ax6.set_ylabel("Fare (GBP)")
ax6.grid(alpha=0.3)

# Panel 7 - Key stats summary text:
ax7 = fig.add_subplot(gs[2, 2:])
ax7.set_facecolor("#161b22")
ax7.axis("off")
stats_text = (
    "KEY FINDINGS SUMMARY\n"
    f"{'─' * 32}\n"
    f"Total Passengers     : 891\n"
    f"Survived             : {df['survived'].sum()} ({df['survived'].mean()*100:.1f}%)\n"
    f"Not Survived         : {(df['survived']==0).sum()} ({(1-df['survived'].mean())*100:.1f}%)\n\n"
    f"Female Survival Rate : {df[df['sex']=='female']['survived'].mean()*100:.1f}%\n"
    f"Male Survival Rate   : {df[df['sex']=='male']['survived'].mean()*100:.1f}%\n\n"
    f"1st Class Survival   : {df[df['pclass']==1]['survived'].mean()*100:.1f}%\n"
    f"2nd Class Survival   : {df[df['pclass']==2]['survived'].mean()*100:.1f}%\n"
    f"3rd Class Survival   : {df[df['pclass']==3]['survived'].mean()*100:.1f}%\n\n"
    f"Median Age           : {df['age'].median():.0f} years\n"
    f"Median Fare          : {df['fare'].median():.2f} GBP\n"
    f"Avg Family Size      : {df['family_size'].mean():.2f}"
)
ax7.text(0.05, 0.95, stats_text, transform=ax7.transAxes,
         va="top", ha="left", color="#c9d1d9", fontsize=10.5,
         fontfamily="monospace",
         bbox=dict(boxstyle="round,pad=0.7", facecolor="#21262d",
                   edgecolor=COLORS[1], linewidth=2))
ax7.set_title("Key Statistics", color="#ffffff", fontsize=11)

save_figure(fig, "08_eda_dashboard.png")

# =============================================================================
# SECTION 13: FINAL SUMMARY PRINT
# =============================================================================
print_header("EDA COMPLETE - FINAL SUMMARY")
print(f"  Total Passengers       : 891")
print(f"  Overall Survival Rate  : {df['survived'].mean()*100:.1f}%")
print(f"  Female Survival Rate   : {df[df['sex']=='female']['survived'].mean()*100:.1f}%")
print(f"  Male Survival Rate     : {df[df['sex']=='male']['survived'].mean()*100:.1f}%")
print(f"  1st Class Survival     : {df[df['pclass']==1]['survived'].mean()*100:.1f}%")
print(f"  3rd Class Survival     : {df[df['pclass']==3]['survived'].mean()*100:.1f}%")
print(f"  Median Age             : {df['age'].median():.0f} years")
print(f"  Median Fare            : {df['fare'].median():.2f} GBP")
print()
print("  KEY INSIGHTS:")
print("  1. Women survived at nearly 4x the rate of men.")
print("  2. 1st class passengers had 2.5x better survival than 3rd class.")
print("  3. Children (<10 years) had higher survival rates.")
print("  4. Small families (2-4 members) survived better than solo travellers.")
print("  5. Higher fare strongly correlates with better survival.")
print("  6. Cherbourg port passengers had highest survival (more 1st class).")
print("  7. Fare column has significant outliers (very expensive tickets).")
print()
print("  CHARTS GENERATED (in visualizations/ folder):")
charts = [
    "01_missing_values.png       - Missing value analysis",
    "02_univariate_numerical.png - Age, Fare, SibSp, Parch distributions",
    "03_univariate_categorical.png - Gender, Class, Embarked counts",
    "04_bivariate_analysis.png   - Survival vs all key features",
    "05_correlation_analysis.png - Correlation heatmap",
    "06_outlier_detection.png    - IQR outlier boxplots",
    "07_hypothesis_test.png      - Chi-Square gender vs survival",
    "08_eda_dashboard.png        - Complete EDA dashboard",
]
for c in charts:
    print(f"  -> {c}")
print()
print("  EDA Analysis Complete! Ready for CodeAlpha Submission.")
