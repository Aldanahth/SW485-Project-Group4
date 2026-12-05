# Task Distribution

Each team member is responsible for implementing her assigned tasks, documenting the results, and contributing her work to the GitHub repository. The responsibilities, deadlines, and milestones for each phase are listed below.

## Contents

- [Phase 1](#phase-1)
- [Phase 2](#phase-2)

---

## Phase 1

### Team Contributions

| Student Name    | Role                                    | Phase 1 Responsibilities                                                                                                                                                                                                             | Deadline         |
| --------------- | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------- |
| الدانة ال ثنيان | Data Inspection & Repository Management | Load and inspect the dataset; examine dimensions, data types, missing values, descriptive statistics, and target class distribution; set up and maintain the GitHub repository and README; collaborate on Key Insights & Challenges. | October 20, 2026 |
| يسرى ال هلال    | Exploratory Data Analysis               | Create histograms, box plots, correlation heatmaps, and feature-versus-target visualizations; document the dataset source and justification; collaborate on Key Insights & Challenges.                                               | October 20, 2026 |
| نجد الغانم      | Data Preprocessing                      | Encode categorical features, scale numerical features, prepare a stratified train/test split, address class imbalance as appropriate, export `preprocessed_data.csv`, and document preprocessing decisions.                          | October 17, 2026 |
| اريام الركيان   | Random Forest Model                     | Explain the model selection, train a Random Forest classifier, tune hyperparameters, and analyze feature importance.                                                                                                                 | October 20, 2026 |
| جمانة العنزي    | Second Classification Model             | Select and justify SVM or Logistic Regression, train the classifier, and tune hyperparameters.                                                                                                                                       | October 21, 2026 |
| ساره الجبرين    | Model Evaluation & Comparison           | Evaluate both models using accuracy, precision, recall, F1-score, confusion matrices, and 5-fold cross-validation; compare model performance; recommend a model for Phase 2; write the Introduction & Problem Statement.             | October 23, 2026 |

### Shared Responsibilities

- Each member writes and executes the code for her assigned section and explains the results.
- الدانة ال ثنيان and يسرى ال هلال collaborate on the Key Insights & Challenges section.
- Each member reviews another member's work according to the agreed peer-review rotation.
- Each member provides a short individual reflection describing what she learned and the challenges she encountered.
- Both notebooks must be executed from the beginning and reviewed before final submission.

### Phase 1 Milestones

| Date             | Milestone                                                                                                                      |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| October 17, 2026 | Complete and share the preprocessed dataset.                                                                                   |
| October 21, 2026 | Complete model training and hyperparameter tuning.                                                                             |
| October 23, 2026 | Complete model evaluation, comparison, and README documentation.                                                               |
| October 24, 2026 | Restart and run both notebooks, verify outputs, review the repository, and submit Phase 1 (deadline extended from October 22). |

---

## Phase 2

Following the handbook's recommendation, roles were rotated between Phase 1 and Phase 2 so that every member worked on a different part of the system.

### Team Contributions

| Student Name    | Role                                               | Phase 2 Responsibilities                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Deadline                                            |
| --------------- | -------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------- |
| نجد الغانم      | Unsupervised Learning (Algorithm 1)                | Clustering rationale; data preparation (removing `Target`); choosing k (Elbow and Silhouette); K-Means implementation; describing each cluster; saving `cluster_profiles.json` and `cluster_model.joblib`; testing the cluster label as an extra Random Forest feature.                                                                                                                                                                                                                                                                                                          | November 26, 2026                                   |
| يسرى ال هلال    | Unsupervised Learning (Algorithm 2 and Comparison) | Second algorithm (Agglomerative clustering, with GMM and DBSCAN considered); comparison table (Silhouette, Davies-Bouldin, WCSS, BCubed); all cluster visualizations (PCA/t-SNE, cluster sizes, feature means); Integration Strategy and Challenges & Limitations sections.                                                                                                                                                                                                                                                                                                      | November 28, 2026                                   |
| الدانة ال ثنيان | Generative AI (Setup and Templates)                | API setup with the key stored securely in `.env`; `genai_utils.py`; designing and documenting the two prompt templates; `prompt_design_rationale.md` (except Lessons Learned).                                                                                                                                                                                                                                                                                                                                                                                                   | November 27, 2026                                   |
| ساره الجبرين    | Generative AI (Evaluation)                         | Test cases (5 per template); quantitative metrics (response length, keyword alignment, Flesch-Kincaid readability, simulated preference rating); qualitative evaluation; best-template selection; ethics; Integration Plan; Lessons Learned; switching the provider to Groq and re-running the evaluation on one model; the before and after mitigation test; fixing `pages/3_AI_Briefings.py` (template, cluster profile, safe fields, error handling); `pages/2_Cohort_Clusters.py`; `Generative_AI/docs/prompt_engineering_notes.md`; and the Phase 2 sections of the README. | November 30, 2026                                   |
| اريام الركيان   | Dashboard (Model Pipeline and Simulator)           | `rf_pipeline.joblib` (preprocessing and tuned Random Forest, verified to match Phase 1 results); `pages/1_Student_Simulator.py` (GPA and academic-progress sliders, prediction with confidence, key-drivers chart, student segment); `task_distribution.md`.                                                                                                                                                                                                                                                                                                                     | Pipeline: November 25, 2026; Page: December 1, 2026 |
| جمانة العنزي    | Dashboard (Main App and Deployment)                | `app.py` (cohort retention KPI cards); `dashboard_utils.py` (shared data loaders and sidebar filters for all pages); AI advising-briefings page for at-risk students; deployment on Streamlit Cloud; updating the README with the app link.                                                                                                                                                                                                                                                                                                                                                                                      | December 1, 2026                                    |

### Shared Files

| File                                                                                                                         | Produced by     | Used by                    |
| ---------------------------------------------------------------------------------------------------------------------------- | --------------- | -------------------------- |
| `Unsupervised_Learning/outputs/cluster_profiles.json`                                                                        | نجد الغانم      | الدانة، ساره، جمانة، اريام |
| `Unsupervised_Learning/outputs/cluster_model.joblib`                                                                         | نجد الغانم      | جمانة، ساره، اريام         |
| `Supervised_Learning/models/rf_pipeline.joblib`                                                                              | اريام الركيان   | جمانة، الدانة، ساره        |
| `Generative_AI/genai_utils.py` with `generate_briefing(student, prediction, probs, top_features, cluster_profile, template)` | الدانة ال ثنيان | ساره، جمانة                |

If a member needed a file that was not finished yet, she used a temporary placeholder with the same name and format and replaced it when the final version was delivered.

### Shared Responsibilities

- Each member writes and executes the code for her assigned section and explains the results.
- Shared notebooks are edited in an agreed order to avoid overwriting each other's work: in the clustering notebook, نجد الغانم first and then يسرى ال هلال; in the Generative AI notebook, الدانة ال ثنيان first and then ساره الجبرين.
- The names of shared files must not be changed, because other members' code depends on them.
- API keys are kept only in `.env` locally or in Streamlit secrets when deployed, and are never committed.
- Each member adds a Phase 2 section to her individual reflection.
- All notebooks are executed from the beginning and the dashboard is tested from the deployed link before final submission.

### Phase 2 Milestones

| Date              | Milestone                                                                                |
| ----------------- | ---------------------------------------------------------------------------------------- |
| November 25, 2026 | `rf_pipeline.joblib` delivered.                                                          |
| November 26, 2026 | K-Means clustering, cluster profiles, and cluster model delivered.                       |
| November 27, 2026 | `genai_utils.py`, prompt templates, and prompt design rationale delivered.               |
| November 28, 2026 | Second clustering algorithm, algorithm comparison, and cluster visualizations delivered. |
| November 30, 2026 | Generative AI evaluation, ethics, and Integration Plan delivered.                        |
| December 1, 2026  | Student Simulator page, main app, Cohort Clusters page, and AI Briefings page delivered. |
