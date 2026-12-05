# Peer Reviews
 
Each member reviewed the work of another member. In Phase 2, every member reviewed a component different from her own, so that everyone understands the full pipeline.
 
## Contents
 
- [Phase 1](#phase-1)
- [Phase 2](#phase-2)
 
---
 
## Phase 1
 
### Peer Review: Initial Data Inspection and Repository
 
**Reviewer:** ساره الجبرين (Member 6, Evaluation & comparison)  
**Reviewed member:** الدانة ال ثنيان (Member 1, Data inspection & repository)  
**Reviewed material:** *Initial Data Inspection* section of `Phase1_Data_Exploration.ipynb`, and the repository README
 
#### What was checked
 
- I re-ran the key numbers from the raw file `Dataset/data.csv` and compared them with the notebook text.
- I read each code cell, its output, and the explanation written below it.
 
#### What works well
 
- **The numbers in the explanations are correct.** I recomputed them from the raw data: 4,424 rows and 37 columns; 29 integer, 7 float and 1 text column; average age at enrollment 23.27; average admission grade 126.98; average first-semester grade 10.64 and second-semester grade 10.23; class counts Graduate 2,209, Dropout 1,421, Enrolled 794.
- **Every output is followed by a short interpretation**, including useful warnings (for example, that some numeric columns are really category codes and should not be read as measurements).
- **The class-imbalance observation is linked to later work** (evaluation with per-class metrics), which is exactly what the models section needed.
- **Dataset loading is robust:** it checks the common paths and falls back to an upload prompt.
- **The README is clear:** it gives the project motivation, dataset description, class-distribution table, member names and IDs, and the repository structure.
 
#### Suggestions for improvement
 
1. **Missing-values chart.** It prints "Glyph 9 missing from font" and "Tight layout not applied" warnings. The cause is the column name `Daytime/evening attendance` followed by a hidden tab character in the raw file. Stripping the column names right after loading (`df.columns = df.columns.str.strip()`) would fix the warnings and the cramped x-axis labels. Since the dataset has no missing values, the chart is a flat line of zeros; a one-line statement may be enough, or the chart could be kept with a short note that its purpose is to confirm completeness.
2. **Add a preview of the data** (`df.head()`) near the beginning of the inspection, so readers can see what a row looks like before reading the data types and statistics.
3. **Introduction & Problem Statement.** The handbook lists this as the first section of the notebook, and it was missing. It has now been added at the top of the notebook.
4. **README milestones.** The milestones table listed October 22 as the final submission; it has been updated to October 24 after the extension.
5. **Library versions.** Adding a `requirements.txt` would make the notebooks reproducible on every machine. This matters because the tuned `C` of the Logistic Regression model can switch between two nearly tied values depending on the environment.
 
#### Overall
 
The inspection section is accurate, clear, and well explained. The suggestions above are small polish items; none of them changes the results.
 
---
 
### Peer Review: Exploratory Data Analysis
 
**Reviewer:** الدانة ال ثنيان (Member 1, Data inspection & repository)  
**Reviewed member:** يسرى ال هلال (Member 2, Exploratory data analysis)  
**Reviewed material:** *Exploratory Data Analysis* section of `Phase1_Data_Exploration.ipynb`
 
#### What was checked
 
- I read the histograms, box plots, correlation heatmap, mutual information analysis, binary-feature charts, and the dropout-by-course chart, together with the written observations under each one.
 
#### What works well
 
- **Categorical codes are separated from continuous features.** Columns such as `Course` and `Marital status` are not treated as numbers, which avoids misleading histograms and correlations.
- **Mutual information is used instead of correlation with the target**, which is the correct choice when the target is made of classes.
- **The observations use real numbers and careful wording.** For example, dropout is about 87% for students whose tuition fees are not up to date versus about 25% for those who pay on time, and the text says "associated with" and not "causes".
- **Limits are stated honestly.** The comparison for international students is marked as less reliable because only 110 students are international.
- **The prediction-timing note links the analysis to the team decision** to predict after the first semester.
 
#### Suggestions for improvement
 
1. **Update the heatmap observation.** It says the team "can consider" combining the correlated semester features, but this was already done in preprocessing (the six 2nd-semester features were removed and `academic_progress` was added). The text can say that the redundancy was addressed.
2. **Add the colour scale meaning** to the heatmap observation (for example, which correlations are considered strong), so readers can interpret the figure without guessing.
 
#### Overall
 
The exploratory analysis is accurate, careful, and clearly connected to the later steps. The suggestions are small wording updates.
 
---
 
### Peer Review: Preprocessing Pipeline
 
**Reviewer:** يسرى ال هلال (Member 2, Exploratory data analysis)  
**Reviewed member:** نجد الغانم (Member 3, Data preprocessing)  
**Reviewed material:** *Preprocessing Pipeline* and *Preprocessed Dataset Ready for Modeling* sections of `Phase1_Data_Exploration.ipynb`, and `Dataset/preprocessed_data.csv`
 
#### What was checked
 
- I re-ran the preprocessing cells and reloaded the saved file.
- I checked that each step matches the team decision (prediction after the 1st semester) and the findings of the exploratory analysis.
 
#### What works well
 
- **The steps are in the correct order to prevent data leakage:** the train/test split is done before rare-category grouping, one-hot encoding, and scaling, and all three are learned from the training data only.
- **The split is reproducible and fair:** 80/20, stratified, `random_state=42`, with the same class percentages in the full data, the training set, and the test set.
- **The six 2nd-semester features were removed**, as agreed by the team.
- **The zero-enrolled case is handled carefully:** `academic_progress` avoids division by zero, and the `no_units_enrolled` flag keeps the 180 affected students separate.
- **Categorical codes are treated as categories**, which matches the exploratory finding that columns such as `Course` are labels, not quantities.
- **The saved file was verified:** 4,424 rows, 104 columns, and no missing values.
 
#### Suggestions for improvement
 
1. **Step 7 numbers:** the text says father's occupation has 46 values, while the printed output shows 41. Both are correct (46 in the full dataset, 41 in the training set), so the text should state both to avoid confusion.
2. **Save the fitted preprocessing objects** (rare-category rules, one-hot encoder, and scaler) so that Phase 2 can transform raw student inputs into the 102 model columns.
3. **Phase 2 pipeline:** the grouping, encoder, and scaler were fitted on the whole training set before cross-validation, so each validation fold had a very small influence on them. A scikit-learn `Pipeline` in Phase 2 would remove this.
 
#### Overall
 
The preprocessing is correct, leakage-free, and well documented, and it follows the team decision.
 
---
 
### Peer Review: Random Forest Model
 
**Reviewer:** نجد الغانم (Member 3, Data preprocessing)  
**Reviewed member:** اريام الركيان (Member 4, Random Forest model)  
**Reviewed material:** *Model 1: Random Forest Classifier* in `Phase1_Supervised_Learning.ipynb`
 
#### What was checked
 
- I read the model selection rationale and ran the code cells to compare the printed results with the preprocessed data.
 
#### What works well
 
- **The rationale is clear:** it explains why Random Forest fits a multi-class problem with mixed features, and lists strengths and weaknesses.
- **The setup is fair:** it uses the shared train/test split from `preprocessed_data.csv`, 5-fold stratified cross-validation, `random_state=42`, and `class_weight="balanced"`, the same as the second model.
- **Tuning is done properly:** `GridSearchCV` tests 27 combinations of `n_estimators`, `max_depth`, and `min_samples_split` with macro F1 as the metric, and the baseline (macro F1 0.663) is compared with the tuned model (0.678).
- **The evaluation is complete:** a classification report per class, a confusion matrix, and the top-10 feature importances (the top ones are `academic_progress`, first-semester approved units, and first-semester grade).
- **The limitation of feature importance is stated:** the scores do not establish causation.
 
#### Suggestions for improvement
 
1. **Add a written interpretation** after the results, explaining the weak *Enrolled* class and the top features, so the reader does not need to read the output alone.
2. **Fix one rationale sentence:** it says Random Forest is less sensitive to missing values, but the dataset has no missing values, so the sentence does not apply here.
3. **Mention library versions:** the selected settings can change with the scikit-learn version, so a note pointing to `requirements.txt` would help reproducibility.
 
#### Overall
 
The Random Forest model is trained, tuned, and evaluated correctly and fairly. The suggestions are about explanation and reproducibility, not about the results.
 
---
 
### Peer Review: Logistic Regression Model
 
**Reviewer:** اريام الركيان (Member 4, Random Forest model)  
**Reviewed member:** جمانة العنزي (Member 5, Second classification model)  
**Reviewed material:** *Model 2: Logistic Regression* in `Phase1_Supervised_Learning.ipynb`
 
#### What was checked
 
- I read the model selection rationale and ran the code cells to compare the printed results with the preprocessed data.
 
#### What works well
 
- **The choice of model is justified:** the rationale lists strengths (interpretability, efficiency, a baseline for comparison) and weaknesses (linear boundaries, sensitivity to preprocessing, class imbalance).
- **The setup matches Model 1:** the same split, 5-fold stratified cross-validation, `random_state=42`, and `class_weight="balanced"`, which makes the comparison fair.
- **Tuning is clear:** five values of `C` are tested, and the tuning table shows the mean macro F1, standard deviation, and rank. `max_iter=3000` avoids convergence warnings.
- **The evaluation is complete:** test accuracy, macro F1, a per-class report, and a confusion matrix.
 
#### Suggestions for improvement
 
1. **Explain the near tie:** `C = 1` (0.6846) and `C = 0.1` (0.6845) are almost equal, so the selected value can change between machines. A sentence saying this would prevent confusion if someone re-runs the notebook.
2. **Add a written interpretation** after the results, especially for the weak *Enrolled* class.
3. **Show the coefficients:** interpretability is the main strength of this model, so a short look at the largest coefficients would support the rationale.
 
#### Overall
 
The Logistic Regression model is trained, tuned, and evaluated correctly and consistently with Model 1. The suggestions are about explanation, not about the results.
 
---
 
### Peer Review: Model Evaluation & Comparison
 
**Reviewer:** جمانة العنزي (Member 5, Second classification model)  
**Reviewed member:** ساره الجبرين (Member 6, Evaluation & comparison)  
**Reviewed material:** *Model Evaluation & Comparison* sections of `Phase1_Supervised_Learning.ipynb`, and the files in `Supervised_Learning/evaluation_results/`
 
#### What was checked
 
- I ran the evaluation cells and compared the printed numbers with the saved CSV files and the results table in the README.
 
#### What works well
 
- **One shared evaluation function** is used for both models, so the metrics are computed in exactly the same way.
- **The metrics fit the class imbalance:** macro F1 is the main metric, with per-class precision, recall, and F1, confusion matrices (counts and row percentages), and 5-fold cross-validation.
- **The comparison is careful:** it includes a McNemar test (p = 0.026), a list of the most frequent mistakes, and how often the two models are right or wrong on the same students.
- **The conclusion matches the numbers:** Random Forest is recommended (74.1% accuracy, macro F1 0.673, after the library versions were pinned) and the weak *Enrolled* class is explained.
- **Next Steps for Phase 2** are specific and connected to the results.
 
#### Suggestions for improvement
 
1. **Results depend on the environment:** the selected hyperparameters can change with the scikit-learn version, so `requirements.txt` should be kept in the repository and mentioned next to the results.
2. **The weak class is described but not improved:** threshold tuning for *Enrolled* is proposed for Phase 2, and a first experiment would strengthen the recommendation.
3. **The coefficient plot** shows only the Dropout class, so adding the other classes would give the full picture of the model.
 
#### Overall
 
The evaluation is complete, fair, and consistent with the numbers in the README. The suggestions are about reproducibility and possible Phase 2 improvements.
 
---
 
## Phase 2
 
### Review Rotation
 
| Reviewer | Reviewed member | Component |
| --- | --- | --- |
| جمانة العنزي | نجد الغانم | K-Means Clustering |
| اريام الركيان | يسرى ال هلال | Agglomerative Clustering and Algorithm Comparison |
| نجد الغانم | الدانة ال ثنيان | Generative AI Setup and Prompt Templates |
| يسرى ال هلال | ساره الجبرين | Generative AI Evaluation |
| الدانة ال ثنيان | اريام الركيان | Model Pipeline and Student Simulator |
| ساره الجبرين | جمانة العنزي | Dashboard Main App, Cohort Clusters, AI Briefings and Deployment |
 
---
 
### Peer Review: K-Means Clustering
 
**Reviewer:** جمانة العنزي (Dashboard: main app and deployment)  
**Reviewed member:** نجد الغانم (Unsupervised learning, Algorithm 1)  
**Reviewed material:** Sections 1.1, 2, 3.1, 5.1 and 6.1 of `Unsupervised_Learning/Phase2_Unsupervised_Learning.ipynb`, `cluster_model.joblib`, and `cluster_profiles.json`
 
#### What was checked
 
- I read Sections 1.1, 2, 3.1, 5.1 and 6.1 of the clustering notebook and checked the printed outputs against the text.
- I checked `cluster_profiles.json` and `cluster_labels_both_algorithms.csv` against `Dataset/data.csv`, because the dashboard loads them directly.
- I tested the saved files in the running dashboard: `cluster_model.joblib` assigns students to segments on the Student Simulator and AI Briefings pages, and the Cohort Clusters page shows the same sizes and dropout rates as the notebook (724 / 79.6%, 291 / 24.7%, 3,409 / 22.7%).
- I loaded `cluster_model.joblib` in our pinned environment (scikit-learn 1.6.1) to check which version it was saved with. 
#### What works well
 
- **No outcome information is used to build the clusters:** `Target` and `split` are removed before clustering, and the true outcomes are used only afterwards to describe the clusters.
- **The choice of k is honest and well argued:** the table shows that k = 2 has the highest silhouette (0.305), and the text explains why k = 3 was chosen instead: it reveals a group with about 80% dropout, while the riskiest group at k = 2 has only 33%.
- **The cluster names do not depend on the cluster numbers:** each name is chosen from the cluster's characteristics (fewest approved units, most credited units), with an assertion that the three names go to three different clusters. This made it safe for the dashboard to show names instead of numbers.
- **The saved files are correct and ready to use:** the notebook checks that the saved pipeline gives the same cluster as the notebook for all 4,424 students, and every field the dashboard reads is present in `cluster_profiles.json`.
- **The model accepts a raw student record:** combining Aryam's preprocessing with K-Means in one pipeline meant the dashboard could call `predict()` on a row from `data.csv` without any extra code.
- **The integration test avoids leakage:** K-Means is re-fitted inside every fold on the training part only, and the conclusion (macro F1 0.698 without and 0.697 with the cluster label) is stated without overclaiming. 
#### Suggestions for improvement
 
1. **scikit-learn version of the saved model:** `cluster_model.joblib` was saved with scikit-learn 1.9.1, while `requirements.txt` pins 1.6.1 for the dashboard and the deployed app. Loading it in 1.6.1 shows an `InconsistentVersionWarning`. The model still predicts correctly in the dashboard, but saving it again with 1.6.1 (and saving the profiles and labels files in the same run, so the cluster numbers stay matched) would remove the warning and the risk.
2. **Record the library version in the notebook:** Section 6.1 notes that its Random Forest numbers differ slightly from Phase 1 because of the scikit-learn version. Printing the version at the start of the notebook would make this easier to check. 
#### Overall
 
The K-Means part is correct, leakage-free, and clearly explained, and the saved model and profiles worked in the dashboard without changes. The main remaining step is to save the model again with the pinned scikit-learn version. 
---
 
### Peer Review: Agglomerative Clustering and Algorithm Comparison
 
**Reviewer:** اريام الركيان (Dashboard: model pipeline and simulator)  
**Reviewed member:** يسرى ال هلال (Unsupervised learning, Algorithm 2 and comparison)  
**Reviewed material:** Sections 1.2, 3.2, 4, 6 and 7 of `Unsupervised_Learning/Phase2_Unsupervised_Learning.ipynb`, and the plots in `Unsupervised_Learning/plots/`
 
#### What was checked
 
- I re-ran both algorithms on `Dataset/preprocessed_data.csv` (without `Target` and `split`) in a separate script and compared the results with the comparison table in Section 4.1.
- I read the algorithm rationale, the choice of k, the interpretation of each metric, the Integration Strategy, and the Challenges & Limitations, and checked each claim against the printed outputs.
- I checked that the Integration Strategy matches what the dashboard really does, because I use `cluster_model.joblib` in the Student Simulator.
 
#### What works well
 
- **The numbers are reproducible.** My re-run gave the same values as the notebook: Silhouette 0.192 (K-Means) and 0.195 (Agglomerative), Davies-Bouldin 2.009 and 2.084, cluster sizes 291 / 3,409 / 724 and 320 / 3,374 / 730, BCubed F1 about 0.55 for both, and an Adjusted Rand Index of 0.946.
- **The second algorithm is chosen with evidence, not only theory.** GMM and DBSCAN are rejected for clear reasons, and the GMM rejection is backed by a test: its silhouette is lower than Agglomerative's for every k from 2 to 6.
- **The choice of k is honest.** The notebook says openly that k = 2 has the highest silhouette and explains why k = 3 was chosen instead (it reveals the no-progress group with about 80% dropout). This is better than following the rule silently.
- **The metrics are read together, not one by one.** The text explains why WCSS slightly favours K-Means (it is what K-Means minimizes), why the silhouette is modest for one-hot data, and why BCubed shows that clusters group students by profile, not by outcome.
- **The deployment choice is practical.** K-Means is chosen for the dashboard because it has `predict()` for new students, while Agglomerative is kept as a check that confirms the same structure.
- **The visualizations are complete and reproducible:** PCA and t-SNE with a fixed `random_state`, cluster sizes, the outcome mix per cluster, and the features that define each cluster.
- **The limitations are specific.** They include the 92% share of the academic features, the O(n²) memory of Agglomerative clustering, and the ethics of using cluster labels.
 
#### Suggestions for improvement
 
1. **The between-cluster variation cell shows an error.** A later upload put back an older copy of the notebook, so this cell is again after Challenges & Limitations and its saved output is `NameError: name 'X' is not defined`. The correct version, with the cell in Section 5.1 and a real output, should be uploaded again.
2. **Integration Strategy, point 2:** it says that the KPI page shows retention per cluster, but `app.py` has no cluster view. The per-cluster view is in `pages/2_Cohort_Clusters.py`, so the sentence should name that page.
3. **Integration Strategy, point 3:** it mentions "GPA/attendance sliders". The dataset has no attendance column, so the simulator uses academic progress instead (this is explained in the README). The sentence should say "GPA and academic-progress sliders".
4. **Integration Strategy, point 4:** it mentions a `{cluster_profile}` placeholder, but the prompt has no placeholders. `genai_utils.py` sends the cluster profile as a field of the JSON input. A small wording change would make this accurate.
5. **Section 5.2 has no code behind it.** The Agglomerative profiles are written with approximate values (~76%, ~7%, ~16%), but no cell prints them. A short cell like the one in Section 5.1 would show where the numbers come from.
6. **Colours in the PCA and t-SNE plots.** The two algorithms number the same groups differently, so the same group has a different colour in the K-Means and Agglomerative panels. Matching the labels before plotting would make the comparison easier to read.
 
#### Overall
 
The comparison is careful, reproducible and honestly explained, and the choice of K-Means for the dashboard is well justified. Except for the cell that needs to be uploaded again, the suggestions are small wording fixes so that the Integration Strategy matches the final dashboard.
---
 
### Peer Review: Generative AI Setup and Prompt Templates
 
**Reviewer:** نجد الغانم (Unsupervised learning, Algorithm 1)  
**Reviewed member:** الدانة ال ثنيان (Generative AI, setup and templates)  
**Reviewed material:** Sections 1 and 2 of `Generative_AI/Phase2_Generative_AI.ipynb`, `Generative_AI/genai_utils.py`, and `Generative_AI/prompt_design_rationale.md`
 
#### What was checked
 
- I read Sections 1 and 2 of `Generative_AI/Phase2_Generative_AI.ipynb`, together with their saved outputs.
- I read `Generative_AI/genai_utils.py` line by line and compared the two prompt templates with the notebook text and with `prompt_design_rationale.md`.
- I checked the notebook's claim that second-semester columns, the Target label and sensitive fields are excluded before anything is sent to the model. I compared it with the allow-list in `pages/3_AI_Briefings.py`.
- I compared the library list in the notebook with `requirements.txt`.
 
#### What works well
 
- **One clear interface.** All model calls go through `generate_briefing(...)` with a single `template` argument. This is why the model could be switched to Groq without changing the rest of the project.
- **The notebook is safe to run.** Every code cell in Sections 1 and 2 is offline. It prints the exact templates the app uses, shows a synthetic example instead of a real student, and does not display the API key.
- **Strong safety instructions.** The code adds rules to both templates. The model must not treat features as causes, and it must not invent attendance or fee balances. Tuition not up to date must be reported only as that status, and zero evaluations must not be read as absence. Cluster details must not be invented when `cluster_profile` is `None`. The rules are specific and match the data, for example the tuition and evaluations cases.
- **The claim about excluded data is true.** The notebook says sensitive fields, the Target and second-semester columns must be excluded upstream. The app does this with `ALLOWED_STUDENT_FIELDS`.
- **Honest documentation.** The rationale file names its limits: predictions can be wrong, importance is not causation, and a human must review the output. The Lessons Learned section reports real problems instead of hiding them.
 
#### Suggestions for improvement
 
No major improvements are needed. One minor note: a few lines of wording from an earlier version (in Section 1.3 and the library list) could be updated to match the current Groq setup.
 
#### Overall
 
The Generative AI setup is clear, safe to run and well documented, and the safety rules are specific to this dataset. The component is complete and ready to be used by the rest of the project.
 
---
 
### Peer Review: Generative AI Evaluation
 
**Reviewer:** يسرى ال هلال (Unsupervised learning, Algorithm 2 and comparison)  
**Reviewed member:** ساره الجبرين (Generative AI, evaluation)  
**Reviewed material:** Sections 3 to 7 of `Generative_AI/Phase2_Generative_AI.ipynb`, `Generative_AI/evaluation_outputs/`, and `Generative_AI/docs/prompt_engineering_notes.md`
 
#### What was checked
 
- I recounted the words of all 20 saved outputs (10 in `raw_outputs.json` and 10 in `raw_outputs_after_mitigation.json`) and compared them with `metrics.csv` and the before-and-after table in Section 3.5.
- I searched all 20 texts for sensitive terms (debtor, special needs, disability, gender, nationality, marital status, age) and searched the five final student messages for any mention of a probability, a risk label or a prediction.
- I read the qualitative evaluation, the template selection, the Ethics and Limitations section and the Integration Plan, and checked that they agree with each other and with the code in `genai_utils.py`.
 
#### What works well
 
- **The numbers are correct.** All 20 word counts match the tables. My search found sensitive terms in exactly 4 of the 10 first outputs (2499 advisor, 3462 advisor, 730 advisor and 730 student) and in none of the 10 outputs after the fix, as reported.
- **The fix was tested, not just assumed.** The same five students, templates, model and settings were run again after the changes, so the before-and-after comparison is fair.
- **The process is transparent.** Every run is saved, including the first mitigation run and the first provider's output, and `evaluation_outputs/README.md` explains each file. The first mitigation run is used to explain why the student template no longer receives the prediction: the prompt rule alone was not enough, so the rule was moved into the code. I checked the five final student messages, and none mentions a probability or a risk label.
- **Quantitative and qualitative checks support each other.** The keyword check is not trusted alone. Reading the texts found problems that the metrics cannot detect, such as advice about "units with low approval rates" when there is no per-unit data.
- **The template choice is justified by the evidence and by the user.** The advisor template scored higher on both evaluations, and the reasons are tied to who reads the text and what a mistake would cost.
- **The limitations are honest:** five cases, one run per case, a heuristic preference rating that favours the advisor template by design, a single evaluator, and outputs that are still above the length limit.
- **The Integration Plan is up to date.** It shows what is done, what is partly done and what remains, and it matches the code.
 
#### Suggestions for improvement
 
1. **The Ethics and Limitations section was written before the fix.** Three sentences now contradict Section 3.5: "the dashboard currently sends the full early-stage student record", "it did not stop … the use of sensitive fields", and the limitation that the length instruction was ignored in 9 of 10 outputs. They should say that this was the situation before the fix and give the result after it (4 of 10 to 0 of 10 for sensitive terms, and 1 of 10 to 5 of 10 inside the requested word range).
2. **Section 3.4 still says the student template is useful "only after the data-minimisation fix below".** The fix is now done, so the sentence should point to Section 3.5.
3. **Sensitive terms for 2499.** The table in Section 3.5 lists "debtor, special needs, age" for this case, while `metrics.csv` counts 2 sensitive mentions. A short note that "age" was found by reading the text, and not by the automatic check, would explain the difference.
4. **README.** The Generative AI "Main finding" describes the problem and the fix but not the result. One more sentence with the 4 of 10 to 0 of 10 result would give readers the outcome without opening the notebook.
 
#### Overall
 
The evaluation is careful, reproducible and unusually honest about what did not work. The mitigation test turns the main problem into a measured improvement. The remaining suggestions are text updates so that the earlier sections agree with the final results.
 
---
 
### Peer Review: Model Pipeline and Student Simulator
 
**Reviewer:** الدانة ال ثنيان (Generative AI, setup and templates)  
**Reviewed member:** اريام الركيان (Dashboard, model pipeline and simulator)  
**Reviewed material:** `Supervised_Learning/Phase2_RF_Pipeline.ipynb`, `Supervised_Learning/rf_pipeline_utils.py`, `Supervised_Learning/models/rf_pipeline.joblib`, and `pages/1_Student_Simulator.py`
 
#### What was checked

- Reviewed the Random Forest pipeline notebook, preprocessing utilities, and Student Simulator implementation.
- Checked the saved validation results for consistency with the Phase 1 model.
- Reviewed how the simulator presents student predictions and hypothetical academic scenarios.

#### What works well

- The pipeline organizes preprocessing and prediction into a reusable workflow.
- The saved validation results support consistency with the original Random Forest model.
- The simulator allows users to explore how changing academic inputs affects model predictions.
- The interface includes guidance that predictions are not final academic decisions.

#### Suggestions for improvement

- Make it clearer that simulated changes do not prove cause-and-effect relationships.
- Explain input constraints more visibly to users.
- Verify that the saved model and clustering files load correctly after deployment.

#### Overall

The pipeline and simulator are well organized and provide useful support for exploring student academic outcomes. The main opportunities for improvement are clearer user guidance and deployment verification.

---
 
### Peer Review: Dashboard Main App, Cohort Clusters, AI Briefings and Deployment
 
**Reviewer:** ساره الجبرين (Generative AI, evaluation)  
**Reviewed member:** جمانة العنزي (Dashboard, main app and deployment)  
**Reviewed material:** `app.py`, `dashboard_utils.py`, `pages/2_Cohort_Clusters.py`, `pages/3_AI_Briefings.py`, and the deployed app
 
#### What was checked

- I ran the app locally and opened the home page, using the filters and the "Dropout rate by" selector.
- I read `app.py` and `dashboard_utils.py` and compared the numbers on the page with the Phase 1 results.
- I opened the deployed app from the README link and used the same pages there.
- I also used the AI Briefings page. Note: I wrote `pages/2_Cohort_Clusters.py` and revised `pages/3_AI_Briefings.py` myself, so my comments on those two pages describe how they fit with the rest of the dashboard and are not an independent review.

#### What works well

- **The numbers are correct.** The cohort cards show 4,424 students, 32.1% dropout, 49.9% graduation and 17.9% still enrolled, which match the Phase 1 class counts (1,421 / 2,209 / 794). The early-warning cards show 209 of 885 students flagged at risk and a model accuracy of 74.1%, which matches the Random Forest result in the README.
- **The model is never scored on its own training data.** The page uses only the 885 held-out test students for the early-warning cards and says so in a caption.
- **Helpful explanations.** Each early-warning card has a tooltip that explains how it is computed (for example, that accuracy does not change with the filters).
- **Small groups are handled carefully.** Groups with fewer than 10 students are hidden by default, with a note and an option to show them, so an unreliable rate is not shown as if it were solid.
- **Clear message for decision-makers.** The page states that the charts show associations, not causes, and that predictions support advisors and are not final decisions.
- **Good structure.** Shared loading, caching and filter code is in `dashboard_utils.py`, so all pages use the same data and model.
- **The AI Briefings page was a good starting point.** It already listed at-risk students and generated a briefing for the selected one.
- **Deployment works.** The deployed app matches the local version, including the AI Briefings page.

#### Suggestions for improvement

1. **AI Briefings page (already addressed).** The first version sent the whole student record to the model, passed no cluster profile, and showed an error trace if the API failed. I changed it to send only an allow-list of academic fields, pass the student's cluster profile, and show a short message on errors. These changes are explained in Sections 3.5 and 5 of the Generative AI notebook.
2. **Gender in the charts.** "Gender label" is available as a "Dropout rate by" option. It is useful for fairness monitoring, but a short note that it must not be used to treat students differently would fit the project's ethics section.
3. **Small style fix.** In `app.py`, the line `st.caption(f"{hidden} group(s) ...")` is indented with three spaces. It works, but four spaces would match the rest of the file.

#### Overall

The main page is clear, accurate and easy to use, and its numbers match the earlier phases. The app is deployed and works. The only remaining suggestions are small: the optional fairness note and the indentation fix.