# University Student Retention & Advisory Dashboard

**Course:** SWE485  
**Group:** 4

## Project Overview

This project focuses on analyzing university student data to identify factors associated with academic performance, student retention, and dropout.

The project aims to explore patterns in student characteristics and academic outcomes and establish a foundation for developing a student retention and advisory dashboard that can support early identification of students at risk of dropping out.

## Motivation

Student dropout is an important challenge for universities because it affects students' academic progress and institutional retention rates. We chose this problem to explore how student characteristics and academic performance can help identify students who may need additional support.

The selected UCI dataset provides relevant demographic, financial, and academic information for investigating these patterns and supporting the development of an early-warning advisory dashboard.

## Dataset Description

The dataset contains **4,424 student records and 37 columns**, consisting of **36 input features** and one target variable.

The features include demographic, socioeconomic, financial, and academic information. The target variable, `Target`, represents three student outcomes: **Graduate, Dropout, and Enrolled**.

The dataset was obtained from the UCI Machine Learning Repository:

[Predict Students' Dropout and Academic Success](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success)

The original dataset is available in `Dataset/data.csv`, and its source and licensing information are documented in `Dataset/dataset_info.txt`.

## Phase 1: Data Exploration

The data exploration and preprocessing steps are documented in `Phase1_Data_Exploration.ipynb`.

The notebook covers:

- Dataset selection and justification.
- Initial inspection of dataset dimensions, structure, and data types.
- Assessment and visualization of missing values.
- Descriptive statistical analysis.
- Analysis and visualization of the target class distribution.
- Exploratory data analysis using histograms, box plots, and correlation analysis.
- Mutual information analysis to identify features associated with student outcomes.
- Comparisons of academic, financial, demographic, and course-related attributes across target classes.
- Preprocessing pipeline and the preprocessed dataset.
- Key insights and challenges identified during exploration.
- Consideration of prediction timing to support early identification of at-risk students.

### Initial Data Inspection

The dataset contains 4,424 records, with no missing values identified during the initial inspection.

The target classes are unevenly distributed:

| Target Class | Number of Records | Percentage |
| ------------ | ----------------: | ---------: |
| Graduate     |             2,209 |      49.9% |
| Dropout      |             1,421 |      32.1% |
| Enrolled     |               794 |      17.9% |

Because of this class imbalance, model evaluation should consider per-class precision, recall, and F1-score in addition to accuracy.

### Key Insights

Exploratory analysis identified several important patterns:

- **Academic performance:** First- and second-semester academic features show strong associations with student outcomes.
- **Financial factors:** Tuition payment status, scholarship status, and debtor status are associated with differences in dropout rates.
- **Student characteristics:** Age at enrollment, gender, and course show differences across student outcomes.
- **Feature relationships:** Several first- and second-semester academic variables are strongly correlated.
- **Data quality:** No missing values were identified, but categorical variables encoded as integers and zero semester grades require careful interpretation.

These findings describe associations observed during exploration and do not establish cause-and-effect relationships.

### Prediction Timing and Preprocessing

The team selected **prediction after the first semester** as the intended early-warning point.

This approach allows the model to use enrollment-time information and first-semester academic performance while excluding all six second-semester features to avoid using information from the future.

The preprocessing pipeline includes:

- Removing the six second-semester features.
- Splitting the dataset into training and testing sets using an **80/20 stratified split**.
- Encoding categorical features.
- Scaling numerical features using parameters fitted on the training data only to prevent data leakage.

The resulting preprocessed dataset is saved in `Dataset/preprocessed_data.csv`. It contains **102 processed features**, the `Target` column, and a column identifying the train/test split.

## Phase 1: Supervised Learning

The supervised learning work is documented in `Supervised_Learning/Phase1_Supervised_Learning.ipynb`.

Two models were trained and tuned on the shared preprocessed dataset using the same train/test split, `random_state=42`, 5-fold stratified cross-validation, macro F1 as the tuning metric, and `class_weight="balanced"`:

- **Model 1: Random Forest**, with hyperparameter tuning and feature-importance analysis.
- **Model 2: Logistic Regression**, with tuning of the regularization strength `C` and a comparison between the baseline (default `C = 1.0`) and tuned models.

Both models were evaluated using the same evaluation approach, including accuracy, per-class precision, recall, F1-score, confusion matrices, 5-fold cross-validation, ROC and Precision-Recall curves (one-vs-rest), and McNemar's test on the test-set predictions.

### Results Summary

| Model               | Test Accuracy | Test Macro F1 | 5-Fold CV Macro F1 |
| ------------------- | ------------: | ------------: | -----------------: |
| Random Forest       |         74.1% |         0.673 |              0.694 |
| Logistic Regression |         71.1% |         0.672 |              0.684 |

- **Recommended model for Phase 2: Random Forest.** It achieved higher test accuracy and a marginally higher test macro F1 than Logistic Regression, as well as a higher cross-validation macro F1. The test accuracy difference was statistically significant according to McNemar's test (`p = 0.026`). Random Forest also provides class probabilities and feature importances for the dashboard. Logistic Regression is retained as an interpretable baseline.
- **Main challenge:** The **Enrolled** class is difficult to predict for both models. Random Forest achieved an Enrolled F1-score of approximately 0.43, while Logistic Regression achieved approximately 0.47. Random Forest had higher Enrolled precision (0.46 versus 0.39), while Logistic Regression had higher Enrolled recall (0.59 versus 0.42). Students who are still enrolled can have academic patterns similar to both future graduates and future dropouts after one semester.
- **Evaluation artifacts:** `Supervised_Learning/evaluation_results/` contains the evaluation tables as CSV files (test metrics overall and per class, confusion matrices, cross-validation scores, misclassifications, baseline vs. tuned Logistic Regression, and ROC-AUC / average precision per class). `Supervised_Learning/plots/` contains the confusion-matrix heatmaps, per-class metrics, cross-validation, feature-importance, ROC, and Precision-Recall charts.

_The results above match the final reported evaluation outputs and Section 3.8 of Notebook 2. If the notebook is re-run, the results and written explanations should be checked again._

### Reproducibility and Dependencies

The repository includes `requirements.txt`, documenting the Python library versions used in the final Google Colab run of Notebook 2. These versions were recorded from the same session that produced the reported evaluation results.

The main dependencies are:

- `pandas==2.2.3`
- `numpy==2.1.3`
- `scikit-learn==1.6.1`
- `scipy==1.16.3`
- `matplotlib==3.10.0`
- `seaborn==0.13.2`
- `joblib==1.6.0`

To install the documented dependencies, run:

`pip install -r requirements.txt`

Different library versions, especially scikit-learn, may lead to different tuned hyperparameters and evaluation results.

**Known limitation:** the Phase 2 clustering model (`Unsupervised_Learning/outputs/cluster_model.joblib`) was saved in a later Google Colab session that used scikit-learn 1.9.1, while `requirements.txt` pins 1.6.1, the version used for the supervised models. Loading the clustering model with 1.6.1 may show an `InconsistentVersionWarning`; the model still assigns the same clusters in the dashboard. Saving it again with scikit-learn 1.6.1 (together with `cluster_profiles.json` and `cluster_labels_both_algorithms.csv`, so the cluster numbers stay matched) is left as a follow-up step.

## Phase 2: Unsupervised Learning

The clustering work is documented in `Unsupervised_Learning/Phase2_Unsupervised_Learning.ipynb`. The class label was removed before clustering, and two algorithms were compared on the same preprocessed features:

| Algorithm            | Silhouette | Davies-Bouldin |     WCSS | BCubed F1 |
| -------------------- | ---------: | -------------: | -------: | --------: |
| K-Means (k = 3)      |      0.192 |          2.009 | 70,788.6 |     0.548 |
| Agglomerative (Ward) |      0.195 |          2.084 | 71,568.2 |     0.543 |

- **Deployed model: K-Means.** It gives almost the same structure as Agglomerative clustering and can assign a new student to a cluster with `predict()`. It is saved in `Unsupervised_Learning/outputs/cluster_model.joblib`, with the written cluster profiles in `cluster_profiles.json`.
- **Segments found:** regular on-track students (3,409 students, 22.7% dropout), no-progress students (724 students, 79.6% dropout), and mature transfer / credited students (291 students, 24.7% dropout).
- **Integration result:** adding the cluster label as an input did not improve the Random Forest, so the clusters are used for segmentation, explanation, and personalizing the AI briefings.

## Phase 2: Generative AI

The work is documented in `Generative_AI/Phase2_Generative_AI.ipynb`, `Generative_AI/prompt_design_rationale.md`, and `Generative_AI/docs/prompt_engineering_notes.md`.

- **Model:** `openai/gpt-oss-20b`, served by Groq through an OpenAI-compatible API. The key is read from the `GROQ_API_KEY` environment variable and is never committed.
- **Templates:** `advisor` (briefing for academic advisors) and `student` (outreach message for students), both implemented in `Generative_AI/genai_utils.py`.
- **Evaluation:** 5 test students with both templates (10 outputs), measured with response length, keyword alignment, Flesch-Kincaid readability, and a simulated preference rating, plus a qualitative review of relevance, completeness, clarity, personalization, and safety.
- **Selected template: `advisor`.** The `student` template stays a draft that an advisor reviews before anything is sent to a student.
- **Main finding:** some outputs repeated sensitive fields (for example debtor status) or added circumstances that were not in the data. The dashboard therefore sends the model only an allow-list of fields, and every text requires human review. When the same 10 cases were run again after this change, outputs with sensitive terms dropped from 4 of 10 to 0 of 10.

## Phase 2: Executive Dashboard

The dashboard is built with Streamlit.

- **Live app:** https://sw485-project-group4-vlpnfnbqyet8g6ms5euchs.streamlit.app/
- **Pages:**
  - `app.py`: cohort KPIs (students, dropout, graduation and enrolled rates), early-warning KPIs (students flagged at risk, model accuracy, average prediction confidence), and filters.
  - `pages/1_Student_Simulator.py`: scenario sliders (1st-semester GPA, academic progress, tuition status, scholarship), prediction with confidence compared with the student's real values, the student's segment (K-Means cluster) before and after the changes, and the key-driver chart.
  - `pages/2_Cohort_Clusters.py`: segment sizes, dropout rate and outcome mix per cluster, and cluster profiles.
  - `pages/3_AI_Briefings.py`: list of students at risk and an AI-generated briefing for the selected student.
- **Model used by the dashboard:** `Supervised_Learning/models/rf_pipeline.joblib` joins the Phase 1 preprocessing and the tuned Random Forest, so it accepts a raw student record (same columns as `Dataset/data.csv`). It is built and verified in `Supervised_Learning/Phase2_RF_Pipeline.ipynb`: its features and test-set predictions are identical to Phase 1. The preprocessing class is in `Supervised_Learning/rf_pipeline_utils.py`, so the app must be run from the repository root.
- **Attendance slider:** The suggested dashboard includes an attendance slider, but the dataset has no attendance column (`Daytime/evening attendance` only records the class schedule, not how often a student attends). The Student Simulator therefore uses **academic progress** (approved units / enrolled units in the 1st semester) instead. The pipeline recalculates `academic_progress` whenever the inputs change, so the model never receives inconsistent values.

### Dashboard Setup

**Run locally**

1. Install the pinned dependencies: `pip install -r requirements.txt` (Python 3.12).
2. Add the Groq API key in a `.env` file in the project root containing `GROQ_API_KEY=your_key`, or in `.streamlit/secrets.toml` as `GROQ_API_KEY = "your_key"`. Both files are in `.gitignore` and are never committed.
3. From the repository root, run `streamlit run app.py`.

**Deployment on Streamlit Community Cloud**

- The app is deployed from this repository's `main` branch with `app.py` as the entry point and Python 3.12. The files in `pages/` appear automatically as sidebar pages.
- `requirements.txt` pins every library. `scikit-learn` stays at `1.6.1` because `rf_pipeline.joblib` and `cluster_model.joblib` were saved with that version, and loading them with another version can fail or change predictions.
- The Groq key is stored in the app's **Settings → Secrets** as `GROQ_API_KEY = "..."`. `pages/3_AI_Briefings.py` copies it from `st.secrets` into the environment, where `genai_utils.py` reads it, so the same code works locally and in the cloud.
- The dashboard needs no notebook to run. It loads saved outputs only: `Dataset/data.csv`, `Supervised_Learning/models/rf_pipeline.joblib`, `Supervised_Learning/evaluation_results/test_metrics_summary.csv`, and the files in `Unsupervised_Learning/outputs/` and `Unsupervised_Learning/plots/`.
- Loaded data and models are cached (`st.cache_data`, `st.cache_resource`), and the language model is called only when the user clicks **Generate briefing**, so page changes and filter changes do not use API quota.
- Before submission, every page was tested from the deployed link, including generating a briefing on the AI Briefings page.

### Visual Analytics Integration

The dashboard brings the three Phase 2 components together on four pages that share the same data, the same model, and the same sidebar filters (course, scholarship, tuition status, gender).

1. **Supervised learning → cohort KPIs and early warning (`app.py`).** The home page shows the cohort's actual outcomes (students, dropout, graduation, and enrolled rates) and the model's early-warning view: students flagged at risk (predicted Dropout probability ≥ 50%), model accuracy, and average prediction confidence. The model scores only the 885 held-out test students from the Phase 1 split, so it is never shown students it was trained on. A donut chart shows the outcome mix, and a bar chart shows the dropout rate by tuition status, scholarship, gender, or course. Groups with fewer than 10 students are hidden by default because their rates are unreliable.
2. **Supervised + unsupervised learning → what-if simulation (`pages/1_Student_Simulator.py`).** Advisors pick a test student and change the 1st-semester GPA, academic progress, tuition status, and scholarship. The page shows how the predicted outcome and its confidence change compared with the student's real values, the student's K-Means segment before and after the changes, and the model's key-driver chart.
3. **Unsupervised learning → cohort segments (`pages/2_Cohort_Clusters.py`).** Each K-Means segment gets a KPI card (size and dropout rate), a size chart, an outcome-mix chart, and an expandable profile with the typical student and suggested support. The PCA and t-SNE plots from the clustering notebook show how the segments are separated.
4. **Generative AI → advising briefings (`pages/3_AI_Briefings.py`).** The page lists the at-risk test students, highest risk first, and generates a briefing for the selected student with `generate_briefing()` from `genai_utils.py`. Both the page and `genai_utils.py` apply an allow-list, so only 1st-semester academic fields, tuition status, and scholarship status reach the language model. Debtor status, age, gender, nationality, parents' data, and the true outcome are never sent. The `advisor` template (the default) also receives the model prediction and probabilities and the academic averages of the student's K-Means segment. The `student` template receives no prediction, probabilities, or segment, and is labelled as a draft for advisor review.

Every page states that the charts show associations, not causes, and that predictions and AI texts support the advisor's decision rather than replace it.

## Repository Structure

```text
SW485-Project-Group4/
├── Dataset/
│   ├── data.csv
│   ├── preprocessed_data.csv
│   └── dataset_info.txt
├── Supervised_Learning/
│   ├── Phase1_Supervised_Learning.ipynb
│   ├── Phase2_RF_Pipeline.ipynb  # builds and verifies rf_pipeline.joblib
│   ├── rf_pipeline_utils.py      # preprocessing used by rf_pipeline.joblib
│   ├── models/               # saved tuned models and rf_pipeline.joblib
│   ├── evaluation_results/   # metrics tables, confusion matrices, predictions
│   └── plots/                # saved visualizations
├── Unsupervised_Learning/
│   ├── Phase2_Unsupervised_Learning.ipynb
│   ├── outputs/              # cluster model, profiles, labels
│   └── plots/                # clustering visualizations
├── Generative_AI/
│   ├── Phase2_Generative_AI.ipynb
│   ├── genai_utils.py
│   ├── prompt_design_rationale.md
│   ├── docs/                 # prompt engineering notes
│   └── evaluation_outputs/   # generated texts and metrics
├── pages/                    # Streamlit dashboard pages
├── docs/
│   ├── task_distribution.md      # roles, responsibilities, deadlines, milestones
│   ├── individual_reflections.md # each member's reflection
│   ├── peer_review.md            # peer reviews between team members
│   └── meeting_notes.md          # team meetings, decisions, and action items
├── Phase1_Data_Exploration.ipynb
├── app.py
├── dashboard_utils.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Group Members

| Student Name    | Student ID |
| --------------- | ---------- |
| الدانة ال ثنيان | 445201311  |
| نجد الغانم      | 445200363  |
| ساره الجبرين    | 445201223  |
| يسرى ال هلال    | 445200254  |
| جمانة العنزي    | 445200400  |
| اريام الركيان   | 445200057  |

## Phase 1 Milestones

| Date             | Milestone                                                                                                                      |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| October 17, 2026 | Complete and share the preprocessed dataset.                                                                                   |
| October 21, 2026 | Complete model training and hyperparameter tuning.                                                                             |
| October 23, 2026 | Complete model evaluation, comparison, and README documentation.                                                               |
| October 24, 2026 | Restart and run both notebooks, verify outputs, review the repository, and submit Phase 1 (deadline extended from October 22). |

## Team Work and Documentation

- Task distribution, shared responsibilities, and milestones: [`docs/task_distribution.md`](docs/task_distribution.md)
- Individual reflections: [`docs/individual_reflections.md`](docs/individual_reflections.md)
- Peer reviews: [`docs/peer_review.md`](docs/peer_review.md)
- Meeting notes and team coordination: [`docs/meeting_notes.md`](docs/meeting_notes.md)

## AI Tools Disclosure

AI tools were used only as supporting resources during the project. The team members carried out their assigned work and reviewed the AI-assisted suggestions to ensure the accuracy of the final code, analysis, and documentation.

**ChatGPT (OpenAI) — الدانة ال ثنيان:**

**Phase 1:** ChatGPT was used to review documentation, clarify EDA findings, and suggest improvements to the missing-values visualization.

**Phase 2:** ChatGPT was used to review the Generative AI notebook, prompt templates, privacy safeguards, evaluation documentation, and wording of the reflection and meeting notes.

All suggestions were reviewed and applied by الدانة as appropriate. She remains responsible for her work and its accuracy.

**Claude (Anthropic) — ساره الجبرين:**

Claude (Anthropic) was used to assist with selected parts of the project, including writing, code structuring, and interpretation of evaluation results. All outputs were reviewed and edited by ساره الجبرين, who is responsible for their accuracy.

**Claude (Anthropic) — يسرى ال هلال:**

**Phase 1:** Claude was used as a supporting reference for code clarification and for refining the phrasing and formatting of the Exploratory Data Analysis section.

**Phase 2:** Claude was used to assist with coding, organizing a misplaced code cell in the unsupervised learning notebook, and cross-checking clustering results against saved outputs. All code cells, analytical outputs, and written content were thoroughly reviewed, validated, and refined by me to ensure technical accuracy and personal authorship.


**Claude (Anthropic) — نجد الغانم:**

Claude (Anthropic) helped me plan and draft the code and wording of the K-Means part. I ran every cell, checked each output, and I am responsible for the accuracy of my part.

**Claude (Anthropic) — اريام الركيان:**

**Phase 1:** Claude was used to help write and debug the Random Forest tuning code and refine the wording of her sections.

**Phase 2:** Claude was used to help plan and write `Phase2_RF_Pipeline.ipynb`, `rf_pipeline_utils.py`, and `pages/1_Student_Simulator.py`, and to find the cause of a mismatch between the pipeline and Phase 1 predictions (row order during training). It also helped draft `task_distribution.md` and her documentation.

All outputs were reviewed and tested by اريام الركيان — she ran the notebook in Colab, verified the results against Phase 1, and tested the Student Simulator locally. She is responsible for the accuracy of her part.


**Claude (Anthropic) — جمانة العنزي:**
Claude (Anthropic) helped me plan and write the code for `app.py`, `pages/2_Cohort_Clusters.py`, and the first version of `pages/3_AI_Briefings.py`, prepare the dashboard for deployment, and draft the Dashboard Setup and Visual Analytics Integration sections. I tested every page locally and from the live link, and I am responsible for the accuracy of my part.

AI tools provided suggestions and clarification only. The team members remained responsible for completing, reviewing, and verifying their own work.
