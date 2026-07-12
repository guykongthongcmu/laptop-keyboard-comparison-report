## data comparison and visualization 672115045 Virawit Kongthong
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

input_path = "data/dataCleaned.csv"
results_dir = "results"

# Code Java is weighted heaviest since the target audience is software engineers
TASK_WEIGHTS = {"Code Java": 0.5, "English 1K": 0.25, "Thai 1K": 0.25}

df = pd.read_csv(input_path, skipinitialspace=True)
df.columns = df.columns.str.strip()
df = df.apply(lambda col: col.str.strip() if col.dtype == "object" else col)
df["Effective WPM"] = df["WPM"] * (df["Accuracy"] / 100)

sns.set_theme(style="whitegrid")

def save_fig(fig, filename):
    os.makedirs(results_dir, exist_ok=True)
    path = os.path.join(results_dir, filename)
    fig.savefig(path, bbox_inches="tight", dpi=150)
    plt.close(fig)
    print(f"Saved {path}")


def plot_wpm_distribution_by_device():
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.boxplot(data=df, x="Device", y="WPM", ax=ax)
    ax.set_title("WPM Distribution by Device")
    save_fig(fig, "wpm_distribution_by_device.png")


def plot_wpm_distribution_by_task():
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.boxplot(data=df, x="Task", y="WPM", ax=ax)
    ax.set_title("WPM Distribution by Task")
    save_fig(fig, "wpm_distribution_by_task.png")


def plot_wpm_by_typist():
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(data=df, x="Processor", y="WPM", errorbar="sd", ax=ax)
    ax.set_title("Average WPM by Typist")
    ax.set_xlabel("Typist")
    save_fig(fig, "avg_wpm_by_typist.png")


def plot_wpm_vs_accuracy():
    devices = df["Device"].unique()
    fig, axes = plt.subplots(1, len(devices), figsize=(5 * len(devices), 4.5), sharex=True, sharey=True)
    for ax, device in zip(axes, devices):
        subset = df[df["Device"] == device]
        sns.scatterplot(data=subset, x="WPM", y="Accuracy", hue="Task", ax=ax, legend=(ax is axes[-1]))
        ax.set_title(device)
    if axes[-1].get_legend() is not None:
        axes[-1].legend(title="Task", bbox_to_anchor=(1.02, 1), loc="upper left")
    fig.suptitle("WPM vs Accuracy by Device")
    save_fig(fig, "wpm_vs_accuracy.png")


def plot_wpm_by_variant():
    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.barplot(data=df, x="Variant", y="WPM", hue="Device", errorbar="sd", ax=ax)
    ax.set_title("WPM by Trial (Variant) and Device")
    save_fig(fig, "wpm_by_variant.png")


def plot_wpm_by_device_dots():
    # Device is categorical, not continuous, so points are plotted with error
    # bars instead of a connecting line (a line would imply a progression
    # between devices that doesn't exist).
    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.pointplot(data=df, x="Device", y="WPM", hue="Task", errorbar="sd",
                  linestyle="none", dodge=0.3, ax=ax)
    ax.set_title("WPM Across Devices (mean ± SD)")
    ax.legend(title="Task", bbox_to_anchor=(1.02, 1), loc="upper left")
    save_fig(fig, "wpm_by_device_dots.png")


def plot_accuracy_by_device_dots():
    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.pointplot(data=df, x="Device", y="Accuracy", hue="Task", errorbar="sd",
                  linestyle="none", dodge=0.3, ax=ax)
    ax.set_title("Accuracy Across Devices (mean ± SD)")
    ax.legend(title="Task", bbox_to_anchor=(1.02, 1), loc="upper left")
    save_fig(fig, "accuracy_by_device_dots.png")


def plot_effective_wpm_by_device():
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(data=df, x="Device", y="Effective WPM", errorbar="sd", ax=ax)
    ax.set_title("Effective WPM by Device (WPM × Accuracy)")
    save_fig(fig, "effective_wpm_by_device.png")


def plot_weighted_wpm_by_device():
    weighted = (
        df.assign(weight=df["Task"].map(TASK_WEIGHTS))
        .groupby("Device")
        .apply(lambda g: (g["WPM"] * g["weight"]).sum() / g["weight"].sum())
        .rename("Weighted WPM")
        .reset_index()
    )
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(data=weighted, x="Device", y="Weighted WPM", ax=ax)
    ax.set_title("Task-Weighted WPM by Device (Code Java weighted 50%)")
    save_fig(fig, "weighted_wpm_by_device.png")

def generate_all_plots():
    plot_wpm_by_device_dots()
    plot_accuracy_by_device_dots()
    plot_wpm_distribution_by_device()
    plot_wpm_distribution_by_task()
    plot_wpm_by_typist()
    plot_wpm_vs_accuracy()
    plot_wpm_by_variant()
    plot_effective_wpm_by_device()
    plot_weighted_wpm_by_device()


if __name__ == "__main__":
    generate_all_plots()
