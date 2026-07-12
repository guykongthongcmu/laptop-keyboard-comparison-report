# Laptop Keyboard Comparison Data Analysis
Virawit Kongthong 672115045
Nattaphat Chakuruang 672115016
Thinappop Srisomboon 672115019

---

## Purpose
Analyzing WPM and accuracy across different devices and processors for **953327 Sec.701 Software Metrics**.

---

## Setup
**1. Create and activate a virtual environment (recommended, see Troubleshooting #2 for why)**
``` bash
python3 -m venv venv
source venv/bin/activate
```
**2. Download dependencies**
``` bash
pip install -r requirements.txt
 ```
**3. Place your `data.csv` in data/ folder**
**4. `Run python analysis_script.py`**

## Troubleshooting
**1. failed to build 'pandas' when getting requirements to build wheel**
This happens when there is a mismatch with the build issue of the setuptools
- quick fix: ``` pip install --upgrade pip setuptools wheel ```
- then try ``` pip install -r requirements.txt ``` again
- if that doesn't work then try ``` pip install --only-binary :all: pandas matplotlib seaborn scipy ```

**2. `pip install` says "Requirement already satisfied" but `python3 script.py` still raises `ModuleNotFoundError: No module named 'pandas'`**
This means `pip` and `python3` are pointing at two different Python installations on your machine (e.g. Homebrew's Python vs. python.org's Python framework build). Packages get installed into one interpreter's site-packages, but the script runs with the other interpreter, which never sees them.
- Check for a mismatch:
  ``` bash
  which python3
  which pip
  python3 -c "import sys; print(sys.executable)"
  pip -V
  ```
  If `python3`'s executable path and the interpreter path shown by `pip -V` don't match, that's the problem.
- Fix: use a virtual environment scoped to this project so `python` and `pip` always agree:
  ``` bash
  python3 -m venv venv
  source venv/bin/activate
  pip install --upgrade pip
  pip install -r requirements.txt
  python comparison_and_visualization.py
  ```
- Alternative fix (no venv): always invoke pip through the same interpreter you use to run the script, e.g. `python3 -m pip install -r requirements.txt` instead of bare `pip install ...`.
- Note: if you're on a Homebrew-managed Python, a bare `pip install <pkg>` may also fail with an "externally-managed-environment" error (PEP 668). Using a venv (above) avoids this entirely — don't use `--break-system-packages` unless you know what you're doing.

## AI Usage
## 1. (Guy) Model: Claude Sonnet 5 Medium Effort
Prompt: 'my program is having trouble with the pandas installation could you have a look and help me troubleshoot this problem?'
Response: 'Root cause: pip and python3 were pointing at two different Python installs (Homebrew's 3.14 vs. python.org framework's 3.12). Pandas installed fine into the 3.12 site-packages, but your script ran under 3.14, which had nothing installed.

Fix applied:
1. Created a project-local virtual environment (venv/) using the framework Python 3.12
2. Installed pandas, numpy, matplotlib, seaborn, scipy into it
3. Found and fixed an unrelated bug in comparison_and_visualization.py — it referenced a Speed column that doesn't exist in your CSV; the actual column is WPM
4. Script now runs cleanly, printing average WPM per device

To run it going forward:
cd "laptop-keyboard-comparison-report"
source venv/bin/activate
python comparison_and_visualization.py

README updated with a new troubleshooting entry (#2) explaining the multiple-Python-installs issue, how to detect it, and the venv fix — plus updated the Setup section to create/activate the venv as step 1, so future group members (or future you) don't hit this.'

## 2. (Guy) Prompt: 
           Type          │                      Shows                       │
├────────────────────────┼──────────────────────────────────────────────────┤
│ Bar chart              │ Average WPM per device                           │
├────────────────────────┼──────────────────────────────────────────────────┤
│ Bar chart              │ Average accuracy per device                      │
├────────────────────────┼──────────────────────────────────────────────────┤
│ Grouped bar chart      │ Average WPM per device, split by task            │
├────────────────────────┼──────────────────────────────────────────────────┤
│ Box plot               │ Spread/consistency of WPM per device             │
├────────────────────────┼──────────────────────────────────────────────────┤
│ Box plot               │ Spread/consistency of WPM per task               │
├────────────────────────┼──────────────────────────────────────────────────┤
│ Bar chart              │ Average WPM per typist                           │
├────────────────────────┼──────────────────────────────────────────────────┤
│ Scatter plot (faceted) │ Speed/accuracy relationship, colored by task     │
├────────────────────────┼──────────────────────────────────────────────────┤
│ Grouped bar chart      │ WPM per trial, split by device — practice effect │
├────────────────────────┼──────────────────────────────────────────────────┤
│ Line chart             │ WPM trend across devices, one line per task      │
├────────────────────────┼──────────────────────────────────────────────────┤
│ Line chart             │ Accuracy trend across devices, one line per task


What do you think about this selection of data comparison types and graph types? Do you think the selected comparisons are enough to be able to justify a concrete statement on which device is most practical for software engineers following the performances of each device across a 60 second timed typing test that spans English 1K, Code Java, and Thai 1K on Monkeytype.

### Model: Claude Haiku 4.5 Extended Thinking
### Response: 

This is a solid, well-thought-out collection that covers most of the key dimensions. Here's my assessment:

## What's Working Well

**The essentials are there:**
- **Summary metrics** (average WPM/accuracy per device) give you the headline numbers
- **Consistency/variability** (box plots) is critical—a device that's fastest on average but wildly inconsistent isn't "practical"
- **Task-specific breakdowns** (grouped bars, faceted scatter) acknowledge that devices behave differently across English vs. Code vs. Thai
- **Practice effects** (trial-by-trial trends) reveal learning curves and whether early struggles disappear
- **Speed-accuracy tradeoff** (scatter plot) prevents the trap of claiming a device is "best" just because it's fastest

## What You Should Consider Adding/Refining

**For a "most practical for software engineers" claim, I'd strengthen these:**

1. **Weight the Code Java task** — Right now it's treated equally to English 1K and Thai 1K. If you're making a claim about *software engineers*, code typing matters more. You might want:
   - A separate analysis prioritizing code performance, or
   - A weighted composite score (e.g., 50% Code, 25% English, 25% Thai)

2. **Error analysis by type** — WPM and accuracy are proxies, but what matters for engineers is:
   - Syntax errors (missed brackets, semicolons) in code
   - Recovery time after errors (do you correct quickly or make more mistakes?)
   - False starts or backspacing patterns
   
3. **Consistency under pressure** — Box plots show spread, but a more targeted metric like:
   - Coefficient of variation (CV) per device
   - Performance in the *last 20 seconds* vs. first 20 seconds (fatigue factor)

4. **Practical thresholds** — e.g., "Is 5 WPM difference between devices meaningful, or within noise?" Statistical significance testing would help.

## Verdict: Sufficient but Needs Framing

**The current selection lets you say:** *"Device X is fastest on average and most consistent across tasks."*

**But to justify "most practical for software engineers," you'd ideally add:**
- A qualitative component (which device felt better to use? less fatiguing?)
- Explicit weighting toward code typing
- Error types and recovery patterns

**My take:** If your claim is **"which device performed best across a balanced typing test,"** yes, this is enough. If your claim is **"which device is most practical for actual software engineering work,"** you're close but need to weight code performance more heavily and dig into error patterns—because in real coding, a typo costs you more than in casual English typing.

What's your hypothesis? Are you expecting one device to dominate all three tasks, or are you expecting device-by-task interactions?

### Model: Gemini 3.1 Pro
### Response:
This is an exceptionally thorough and well-thought-out selection of visualizations for a performance study. You’ve successfully covered the critical dimensions of typing performance: central tendency (averages), variance (consistency/spread), correlations (speed vs. accuracy), and temporal effects (practice/learning curve).

However, to answer your core question: **While these comparisons are excellent for showing *performance*, they are not quite enough on their own to definitively justify which device is most *practical* for a software engineer.** Here is a candid breakdown of what works perfectly, a few data visualization corrections you should make, and what is missing to make that final "concrete statement" about practicality.

---

### **1. What Works Exceptionally Well**

Your selection does a great job of isolating variables.

* **The Box Plots:** Including box plots for spread/consistency is fantastic. For a software engineer, a keyboard with a slightly lower average WPM but a very tight consistency (small box/whiskers) is often more practical than a keyboard with high peak speeds but massive error variance.
* **The Faceted Scatter Plot:** Mapping speed vs. accuracy colored by task will clearly show if a device forces a trade-off (e.g., "Device A is fast for Code Java, but accuracy plummets").
* **Practice Effect Tracking:** Looking at WPM per trial split by device is crucial for evaluating the learning curve of a new device (especially if testing ergonomic or split keyboards).

### **2. Graph Type Corrections (The Line Chart Issue)**

There is one significant data visualization flaw in your table:

* **The Problem:** Using a **Line chart** for "WPM/Accuracy trend across devices."
* **The Fix:** Line charts should only be used to show continuous data (like time or sequential trials). "Devices" (e.g., Keyboard A, Keyboard B) are categorical/nominal variables. Connecting them with a line implies a continuous relationship that doesn't exist.
* **Alternative:** To show a trend across devices per task, use a **Dot Plot with Error Bars** or stick to the **Grouped Bar Chart**. If you are specifically comparing exactly *two* devices to see how individual typists performed on both, a **Slopegraph** is highly effective.

### **3. Bridging "Performance" to "Software Engineer Practicality"**

To make a concrete statement about *practicality for software engineers*, you need to adjust your analytical lens to address their specific needs:

* **Task Weighting:** A software engineer's primary technical tool is code. In your analysis, the "Code Java" task carries significantly more weight than "English 1K" or "Thai 1K". If Device A wins on English 1K but Device B wins on Code Java (due to better access to symbols like `{}`, `[]`, `;`, and camelCase formatting), Device B is more practical. Your analysis must explicitly isolate and weigh the Code Java results heavily.
* **Confidence Intervals / Statistical Significance:** Averages can be misleading. If Device A averages 85 WPM and Device B averages 82 WPM, you cannot state Device A is "better" unless you prove that 3 WPM difference is statistically significant (using a t-test or ANOVA). You should add **Error Bars (95% Confidence Intervals)** to your Bar Charts.
* **The Missing Metric: Ergonomics & Fatigue:** A 60-second typing test measures sprint speed, not marathon endurance. Software engineers type for hours a day. "Practicality" is heavily dictated by comfort, wrist strain, and actuation force. To make a concrete justification, your quantitative data (these charts) should ideally be paired with qualitative survey data (e.g., a Likert scale on perceived fatigue after using each device).

---

### **Summary Verdict**

Your charts will brilliantly answer: *"Which device yields the fastest and most accurate 60-second typing performance across different languages?"* To answer *"Which device is most practical for a software engineer?"*, you must heavily emphasize the Java Code specific charts, prove the performance differences are statistically significant, and acknowledge that a 60-second test cannot account for all-day physical comfort.

Since the "Code Java" task is the most vital for this demographic, do you plan on tracking specific error types during that test (for instance, tracking if certain devices cause more missed keystrokes on specific symbols like brackets or semicolons)?

### Model: ChatGPT Free Version
### Response:
Overall, I think this is a strong set of visualizations for describing the data. It covers the three main aspects you'd want in a typing-device comparison:

* **Performance** (WPM)
* **Accuracy**
* **Consistency/variability**
* **Task-specific behavior** (English, Java code, Thai)

However, if your goal is to make a **defensible conclusion** such as:

> "Device X is the most practical typing device for software engineers."

then the graphs alone are **necessary but not sufficient**. You'll also want statistical analysis to show that any observed differences are unlikely to be due to random variation.

### What your current graphs do well

| Comparison                    | Purpose                                   | Good choice?     |
| ----------------------------- | ----------------------------------------- | ---------------- |
| Average WPM per device        | Overall speed                             | ✅ Excellent      |
| Average accuracy per device   | Overall accuracy                          | ✅ Essential      |
| Average WPM by task           | Device performance depends on typing task | ✅ Very important |
| WPM box plot by device        | Shows consistency and outliers            | ✅ Excellent      |
| WPM box plot by task          | Shows task difficulty                     | ✅ Good           |
| Average WPM per typist        | Shows participant differences             | ✅ Good           |
| Speed vs accuracy scatter     | Reveals trade-off                         | ✅ Excellent      |
| WPM per trial                 | Practice/learning effects                 | ✅ Very useful    |
| WPM trend across devices      | Overall pattern                           | ✅ Good           |
| Accuracy trend across devices | Accuracy pattern                          | ✅ Good           |

I would consider these enough for a solid exploratory data analysis.

---

## What is missing?

If this is for a dissertation, thesis, or research paper, I'd add a few more comparisons.

### 1. Accuracy by device and task

You already have

* average accuracy per device

I'd also include

> **Grouped bar chart: Accuracy per device split by task**

Why?

Software engineers don't only type English.

One device may have

* 99% English accuracy
* 90% Java accuracy
* 97% Thai accuracy

while another is consistently around 97%.

This matters.

---

### 2. Combined performance metric

A device with

* 95 WPM
* 85% accuracy

isn't necessarily better than

* 85 WPM
* 99% accuracy.

Many HCI papers therefore report an adjusted score, such as

* Corrected WPM
* Net WPM
* Effective WPM

For example

> Effective WPM = WPM × Accuracy

or another accepted metric.

This can produce

**Bar chart**

* Effective WPM per device

This is arguably more representative of productivity.

---

### 3. Per-task box plots by device

Currently you have

> Box plot of WPM per device

Consider also

> Box plot of WPM by device within each task

For example

English:

Keyboard
Controller
Joystick

Java:

Keyboard
Controller
Joystick

Thai:

Keyboard
Controller
Joystick

This immediately shows variability for each task.

---

### 4. Individual participant trajectories

Suppose you have 20 typists.

A line graph with

one line = one participant

across

Keyboard → Controller → Joystick

can show whether

everyone improves

or

only a few participants drive the average.

Sometimes averages hide this.

---

### 5. Confidence intervals or error bars

Average bars alone don't show uncertainty.

Instead of

Average WPM

use

Average WPM ± 95% confidence interval

or

Standard error.

This strengthens your conclusions considerably.

---

## The biggest thing you're missing

Your project asks

> Which device is most practical for software engineers?

That isn't purely a visualization question.

You also need inferential statistics.

Examples include:

* Repeated Measures ANOVA
* Friedman Test (if data are non-normal)
* Paired t-tests with correction
* Wilcoxon signed-rank tests

Those tests answer questions like

> Is the keyboard significantly faster than the controller?

rather than merely

> The keyboard appears faster.

Without statistical testing, your conclusion should be phrased cautiously as:

> "The keyboard showed the highest average performance in this sample."

rather than

> "The keyboard is the best."

---

## One thing I'd reconsider

You have both

* Grouped bar chart (Average WPM by task)
* Line chart (WPM trend across devices)

These display nearly the same information.

Since the device categories (Keyboard, Controller, Joystick, etc.) are **categorical rather than continuous**, a grouped bar chart is often more appropriate. A line chart can imply continuity or progression where none exists.

Unless you're specifically emphasizing comparison across ordered devices, I would keep the grouped bar chart and consider replacing the line chart with another visualization, such as a heatmap of average WPM or accuracy by device and task.

---

## Overall assessment

I'd rate the visualization selection **8.5–9/10**.

The current set is sufficient for a thorough descriptive analysis, showing overall performance, consistency, learning effects, participant differences, and the relationship between speed and accuracy.

To support a strong research conclusion about which device is most practical for software engineers, I would add:

* A grouped bar chart of **accuracy by device and task**.
* A combined productivity metric such as **Effective WPM** (or another justified corrected speed metric).
* Error bars or confidence intervals on mean plots.
* Inferential statistical tests (e.g., repeated-measures ANOVA or Friedman test, depending on assumptions) to determine whether observed differences are statistically significant.

With those additions, you'd have both the descriptive evidence and the statistical support needed to justify a well-founded conclusion.

### AI Response Review & Rating
- Claude: it did give a really consise and detailed analysis of the type of graphs we were going to use to compare the data, and it even included more comparisons that we should make for example, error-type analysis with things like syntax error.
- Gemini: gemini was not surprising that it was the strongest critique out of all three since I selected the 3.1 Pro model to response to my prompt. Gemini even caught something that the other models did not which was the mistake with my devices graph that used a line chart because the data is not continous which does not produce a good visualization and analysis on what is happening within the data.
- ChatGPT: as expected the free version does not produce an amazing response with certain things like explaining about the use of joysticks, keyboard, controllers, etc which misleads the purpose of this experiment. Funny enough it was the one model that responsed in very high detail however, the quality not so much.
- **Overall**: I really liked how the three models did come to a similar conclusion though. They all agreed on the big picture that the selection of graphs are good for describing what happened however, it is still not enough to justify which device is the best. I would have weight the Java Code more since the purpose of the experiment is to find a suitable device with good typing characteristics and performance aimed for Software Engineers. I give these ratings to the models: **(8/10 Claude, 9.5/10 Gemini, 4/10 ChatGPT)**

## 3. (Oat) Prompt 1:
now we want this Person 1: Data Preparation & Basic Stats

Load the CSV file
Clean the data (handle the % in Accuracy column)
Calculate descriptive statistics (mean, std dev, min, max)
Create simple output showing data overview
Skills learned: Data cleaning, pandas basics

Person 2: Comparisons & Visualizations

Compare devices (which is fastest?)
Compare processors (which is best?)
Create bar charts and box plots
Skills learned: Data aggregation, matplotlib/seaborn

Person 3: Advanced Analysis & Insights

Run statistical tests (ANOVA - is difference significant?)
Calculate correlations (speed vs accuracy tradeoff)
Interpret results and write conclusions
Skills learned: Statistical testing, interpreting results  and i will do the 3 and my team do 1 and 2 so i want u to tell me what is Run statistical tests (ANOVA - is difference
  significant?)
  Calculate correlations (speed vs accuracy tradeoff)
  Interpret results and write conclusions tell me first and wait me ask to do next step
for data i sent it to u it a test between krybord of any laptop test by type word we have WPM,Accuracy to test

### Model: Claude Sonnet 5 (High Effort)
### Response:
[Likely] Your "Processor" column isn't processors — it's Guy, Oat, Namo, the same three names repeated identically across every Device × Task × Variant combo (27 rows each, 81 total). That's not hardware, that's typists. Person 2's "compare processors" task and your ANOVA plan both need to know this before anyone codes anything, because it changes the design from independent groups to repeated measures — the same three people typed on all three devices, so Device-level ANOVA violates the independence assumption if you run it naively (one-way, unpaired). You'd want a two-way ANOVA (Device × Typist, or Device × Task) or a repeated-measures ANOVA, not the textbook one-way version. Worth raising with your team now, not after Person 2 hands you grouped bar charts built on the wrong factor.

On to your actual question — what your three deliverables mean concretely for this data:

**ANOVA (is the difference significant?)**
Null hypothesis: all group means are equal — e.g., mean WPM is the same across Macbook Air / Macbook Pro / Acer NitroV15. The F-statistic compares between-group variance to within-group variance; p < 0.05 conventionally means "reject the null, at least one group differs." Given the design flaw above, you have two honest options: (a) two-way ANOVA with Device and Typist (or Task) as factors, which also tells you if there's an interaction effect — e.g., maybe Acer is only slower for Thai text, not English; or (b) collapse to one Typist × Device cell mean before testing, sacrificing power but respecting independence. [Guessing] on which your instructor expects — worth checking the assignment brief. Either way, ANOVA alone won't tell you *which* pairs differ — that needs a post-hoc test (Tukey HSD) if the omnibus F is significant.

**Correlation (speed vs accuracy tradeoff)**
Pearson r between WPM and Accuracy across all 81 rows (or within subgroups). Negative r supports the tradeoff story — typing fast costs accuracy. Near-zero or positive r kills that narrative — some typists are just better across the board. [Certain] this requires Accuracy as a float (Person 1's cleaning job), so you're blocked until that column exists without the % sign. Report r and p-value, and honestly a scatter plot with Device or Typist colored in will tell you more than the coefficient alone, since Namo (32 avg WPM) and Guy (80+ avg WPM) look like categorically different typing profiles, not points on one continuous tradeoff curve.

**Interpretation and conclusions**
This is where you write what the numbers mean, not restate them. Which device wins and is the margin real or noise (tie ANOVA result to WPM range you're looking at — differences of 5-10 WPM between devices look small next to the ~15-90 WPM spread across typists). State the tradeoff finding plainly — supported, not supported, or "it's really a typist effect, not a device effect." Flag limitations: n=3 typists is tiny, repeated-measures independence issue above, and unequal task difficulty (Thai 1K clearly tanks everyone's WPM vs English) confounding raw comparisons unless you control for Task.

Tell me when you want to move to actually building this — I'd want the cleaned CSV from Person 1 (with Accuracy as float) before writing any test code.

### Model: Gemini Pro Flash
### Response:
Since you are taking on **Person 3: Advanced Analysis & Insights**, your job is to look at the numbers your teammates find and prove whether the differences are *actually* meaningful, or just random luck.

Here is a breakdown of what these concepts mean for your laptop keyboard data, explained simply before we dive into your specific dataset.

---

### 1. Run Statistical Tests (ANOVA: Is the difference significant?)

Your teammate (Person 2) might look at the data and say, *"Hey, the Macbook Air has an average of 60 WPM, and the Acer Nitro has an average of 58 WPM. The Macbook is faster!"* But in statistics, we have to ask: **Is that 2 WPM difference real, or did someone just have a good coffee day while testing the Macbook?**

* **What ANOVA (Analysis of Variance) does:** It compares the averages of three or more groups (in your case, the different laptop devices) at the same time.
* **What it tells you:** It looks at the spread of the data and gives you a **p-value**.
* If the **p-value is very small (usually less than 0.05)**, it means: *"Yes, the difference between these keyboards is statistically significant. The keyboard design actually affects typing speed."*
* If the **p-value is large (greater than 0.05)**, it means: *"No, the difference is just random noise. The keyboards perform basically the same."*



---

### 2. Calculate Correlations (Speed vs. Accuracy Tradeoff)

When people type faster, they often make more mistakes. This is the classic "speed vs. accuracy tradeoff."

* **What Correlation does:** It calculates a number between **-1 and +1** (called Pearson's $r$) to see how **WPM** and **Accuracy** move together.
* **How to interpret it:**
* **Negative Correlation (e.g., -0.6):** As WPM goes *up*, Accuracy goes *down*. (The faster they type, the more mistakes they make).
* **Positive Correlation (e.g., +0.5):** As WPM goes *up*, Accuracy also goes *up*. (Unlikely here, but it means fast typists are also more accurate).
* **Zero Correlation (e.g., 0.0):** Speed and accuracy have nothing to do with each other on these keyboards.



---

### 3. Interpret Results & Write Conclusions

This is where you bring it all together. Instead of just showing math formulas, you tell the story of the data:

* *"Even though the Asus laptop looked faster on the bar chart, our ANOVA test proved that the difference isn't statistically significant, meaning users will type at roughly the same speed on all tested laptops."*
* *"We found a strong negative correlation between speed and accuracy, suggesting that tighter key spacing might be causing more typos when users rush."*

---

I am ready when you are. Whenever your team is ready or you want me to help you run these exact calculations on your uploaded dataset, just let me know what you'd like to do next!

---

## 4. (Oat) Prompt 2:
so can u make graph by python to show in case 3 of anova

### Model: Claude Sonnet 5 (High Effort)
### Response:
[Certain] The two-way test confirms the flag from earlier: Device is not significant (F=0.35, p=0.71), but Typist is (F=19.15, p=2.1×10⁻⁷). Your "which device is fastest" question has no real answer in this data — the WPM spread is almost entirely Guy vs. Oat vs. Namo, not Macbook vs. Acer. If Person 2 builds a bar chart ranking devices by WPM without controlling for this, it'll show noise as signal.
The interaction plot in the PNG shows the three typists' device rankings running roughly parallel — no crossover, interaction p=0.997 — so at least the device effect isn't hiding inside a "device X works better for typist Y" pattern. It's just genuinely flat.
Correlation: r=0.285, p=0.0099 — small but statistically significant, and positive, not negative. That kills the "speed costs accuracy" tradeoff narrative your task brief hints at. Faster typists here are slightly more accurate, not less. Worth stating plainly in your write-up rather than forcing the data into the tradeoff framing.
Files saved: the script (anova_analysis.py) and the two-panel figure (anova_device_typist.png) — boxplot with ANOVA stats on the left, interaction plot on the right.
What's next — want the Task variable (English/Java/Thai) folded in as a third factor, since Thai clearly tanks everyone's WPM and could be masking a device effect within task?

### Model: Gemini Pro Flash
### Response:
Your Insights & Interpretation (What you tell your team)
Here are the real findings from running this code on your dataset:
ANOVA - Does the Keyboard Device Matter?
Result: p=0.783 (which is much greater than 0.05).
Interpretation: There is no statistically significant difference in typing speed (WPM) between the Macbook Air, Macbook Pro, and Acer NitroV15. The small differences your teammates found in the averages are just random noise. The physical laptop keyboards perform roughly the same.
ANOVA - What does matter?
Result: Task type (English 1K vs. Thai 1K vs. Code Java) has a p<0.001 (Highly Significant).
Interpretation: Typing speeds change drastically depending on what the user is typing (e.g., coding Java syntax slowing people down vs. typing standard English words).
Correlation - Speed vs. Accuracy Tradeoff
Result: r=+0.285, p=0.0099.
Interpretation: Surprisingly, there is a significant positive correlation here! Instead of speed causing more mistakes (negative correlation), the data shows that as WPM goes up, Accuracy also goes up. This means that the naturally faster typists in your group (like "Guy") are also your most accurate typists, rather than people rushing and making typos.
Let me know if you would like me to explain how to draft the final presentation report next, or if you want to explore any further details!

### AI Response Review & Rating
(เขียนรีวิวและให้คะแนน AI ของคุณ Oat ที่นี่)



