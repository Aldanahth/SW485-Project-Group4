# Individual Reflections

Each team member reflects below on what she learned and the challenges she faced in each phase of the project.

## Contents

- [Phase 1](#phase-1)
- [Phase 2](#phase-2)

---

## Phase 1


### الدانة ال ثنيان

_Data Inspection & Repository Management_

#### What I Learned

I learned that understanding the dataset is an important first step before starting any analysis. I used Python to check the number of rows and columns, the data types, and basic statistics, which gave me a clear idea of what the dataset contains and how it is organized.

I also learned how to check for missing values and visualize them. Even though our dataset had no missing values, I understood why this step is necessary before working with the data, and creating the chart helped me practice presenting information in a way that is easy to understand.

Analyzing the target class distribution showed me that Graduate is the largest class and Enrolled is the smallest. This made me realize that the classes are imbalanced and that we should keep this in mind when evaluating our models.

Working with GitHub also developed my existing skills. Although I had used it before, this project gave me more experience in organizing a repository, managing project files, and updating the README for the team. I also became more comfortable using Google Colab, running code cells in the correct order, and saving notebooks with their results.

Overall, this project improved my Python skills and helped me understand the importance of data inspection, clear documentation, and teamwork. I feel more confident working with datasets and managing my contribution to a group project.

#### Challenges I Faced

One challenge was making sure that the notebook ran correctly and that all the results were saved after making changes. I also needed to keep the GitHub repository organized and make sure the README matched the project files. These experiences helped me become more careful when reviewing my work and managing updates.

---

### يسرى ال هلال

_Exploratory Data Analysis_

#### What I Learned

Before this project, I thought that if a column contained numbers, I could simply treat it as a number. I learned that some columns, such as Course, use numbers only as labels, so I now check what each column really means before working with it.

I also learned that not every method works in every case. At first, I used correlation with the target, but a teammate explained that it does not work well when the target is made of categories. That is when I learned about mutual information and why it was a better choice here.

Working on the charts taught me how to read them and not only how to make them. I learned to ask what each chart is really showing and to describe it in simple words, using real numbers from the data. I also learned to be careful with my wording: two things appearing together does not mean that one causes the other, so I use "associated with" instead of saying that something causes dropout.

The prediction-timing issue made me think about how the system would work in real life. A model can look very good, but if it uses information we do not have yet, it is not useful.

Finally, I learned how helpful teamwork can be. My teammates found mistakes that I had not noticed, and fixing them made our work much better.

#### Challenges I Faced

1. **Identifying the real type of each feature:** At first, all columns looked numeric, but many of them, such as `Course` and `Application mode`, are codes for categories. I had to separate the features into continuous, binary, and categorical groups and choose a suitable chart for each group.

2. **Measuring the relationship with a multi-class target:** In my first version, I encoded the target as 0, 1, and 2 and included it in the correlation heatmap. During the review, a teammate pointed out that Pearson correlation assumes equal distances between values, which is not true for outcome categories. I removed the target from the heatmap and used mutual information, box plots, and proportion charts instead.

3. **Loading the data correctly:** The file uses semicolons instead of commas, and the column name `Daytime/evening attendance` contains a trailing tab character, so I had to set the separator explicitly and clean the column names.

4. **Writing observations that match the data:** Some of my first observations were based on patterns I expected to see. After running the code on the real data, I found that some of them were not accurate, such as the difference for displaced students and the interpretation of zero grades. I corrected them and added the actual numbers.

5. **Avoiding cause-and-effect claims:** Some of my early wording suggested that features cause dropout. I rewrote the observations to describe associations only.

6. **Prediction timing:** The features most associated with the outcome (semester grades) are not available when a student first enrolls, which conflicts with the goal of early identification. I raised this with the team, and we decided to predict after the 1st semester.

---

### نجد الغانم

_Data Preprocessing_

#### What I Learned

I learned how to decide which data a model should use, and that every choice is a trade-off. Our system is meant to help academic advisors warn students early. The dataset records six results for each of the two semesters: credited, enrolled, evaluated, and approved units, the grade, and units without evaluation. The second-semester results would make the model more accurate, but they only exist after the second semester ends, which is too late for an early warning. As a team, we compared the options, decided not to use the second-semester data, and chose to warn the advisor at the end of the first semester. I then cleaned the data to match that decision.

I also learned how to adapt when the data does not match the plan. The suggested dashboard includes GPA and attendance sliders, but when I checked the column names, I found that the dataset has no attendance column. I proposed to my teammates that we use what the data already has, and we agreed on an academic progress measure: approved units divided by enrolled units. While preparing it, an AI tool inspected the data and found a special case: 180 students enrolled in zero units, which makes the division impossible, and it helped us flag them. It also gave me a brief on the order of the steps, which showed me that cleaning data is a series of decisions. As a beginner, I ran every step myself and checked each output.

Finally, I learned that a number does not always mean a quantity. Codes such as Course are labels, not measurements, so they need different handling from real numbers.

#### Challenges I Faced

One challenge was deciding which features were available at the first-semester prediction point, since second-semester information could not be used. I also had to handle students with zero enrolled units when calculating academic progress. Making sure that encoding, scaling, and other preprocessing steps used training data only helped me understand how to prevent data leakage.

---

### اريام الركيان

_Random Forest Model_

#### What I Learned

Before this project, I thought that training a machine learning model was simply a matter of running a few lines of code with default settings. I learned that proper hyperparameter tuning with GridSearchCV, and choosing the right evaluation metric, such as macro F1 instead of basic accuracy, is essential for measuring the performance of all classes fairly, especially when predicting multi-class student outcomes like Dropout, Enrolled, and Graduate.

I also learned to look much more closely at the structure of the preprocessed dataset. A teammate pointed out that the split column should only be used to separate the training and testing sets and not be treated as a feature. This reminded me how important it is to coordinate with the team and understand every column in the data pipeline to avoid errors.

Working on the feature importance plot helped me understand how to interpret what the model is actually learning, and not only how to generate charts. I learned to analyze which demographic and academic factors drive the Random Forest predictions.

I also learned how important version control and clean collaboration are. Managing Jupyter notebooks and updating code on GitHub taught me to keep the repository structured and consistent for everyone.

Finally, I learned how valuable teamwork and code alignment can be. Discussing our approach with teammates helped us catch small pipeline details early and made our final modeling phase more robust.

#### Challenges I Faced

Choosing hyperparameters was challenging because testing more combinations increased the training time, while several settings gave very similar scores. Predicting the Enrolled class was also difficult even after tuning. These results taught me to look beyond overall accuracy and interpret model performance carefully.

---

### جمانة العنزي

_Second Classification Model_

#### What I Learned

Before this project, I thought that building a machine learning model was mostly about choosing an algorithm, training it, and checking its accuracy. I learned that there is much more to it, especially when predicting student outcomes across three classes: Dropout, Enrolled, and Graduate.

I learned that different models approach prediction differently. Logistic Regression works differently from Random Forest, which combines many decision trees, and working with both helped me understand why it is useful to try different algorithms instead of assuming that one will always perform best.

I also learned the importance of hyperparameter tuning. For Logistic Regression, I used GridSearchCV to test different values of `C` and selected the best setting based on macro F1. This showed me that performance changes with a model's settings, and that we should use cross-validation on the training data to choose them instead of relying on a single result.

I learned why accuracy alone is not enough to evaluate a model. Our classes have different sizes, so a model can perform well overall while struggling with one class. Precision, recall, F1-score, and the confusion matrix show these differences and which classes are confused with one another. A fair comparison also requires both models to use the same training and test sets and the same metrics; otherwise, differences might come from how the data was split or evaluated, not from the models.

One of the most important lessons was that a higher score does not automatically mean a model is the best choice. Since our goal is to help universities identify students at risk of dropping out, we need to pay particular attention to how well each model identifies the Dropout class, while also considering the other classes.

Finally, I learned that teamwork is essential in machine learning projects. Each member is responsible for a different part, but the parts must fit together, and discussing the findings as a team leads to a more reliable decision-support system. Machine learning is not only about writing code; it is also about making thoughtful decisions and understanding what the results mean.

#### Challenges I Faced

One challenge was choosing a regularization setting because different values of C produced almost the same cross-validation scores. I also had to use the same preprocessed data and train/test split as Random Forest to keep the comparison fair. Balancing precision and recall for the Enrolled class helped me understand the trade-offs between evaluation metrics.

---

### ساره الجبرين

_Model Evaluation & Comparison_

#### What I Learned

My part was to evaluate and compare the Random Forest and Logistic Regression models. The main lesson was that accuracy alone is misleading when one class is small: *Enrolled* is only about 18% of the students, so I used macro F1 as the main metric and looked at precision, recall, and F1 for each class. The confusion matrices, the ROC curves, and the Precision-Recall curves showed that Dropout and Graduate are separated well, while Enrolled is the class the models mix up most.

I also learned the difference between cross-validation on the training data and the final test set, and why both are needed: cross-validation shows how stable a model is across different parts of the training data, and the test set gives the final estimate on students the model has never seen. In addition, I learned how to use a McNemar test to check whether an accuracy gap between two models could be just chance. In our results, the accuracy gap was statistically significant, while the macro F1 scores were almost identical, so I learned to describe the advantage of Random Forest carefully and not overstate it.

Finally, I learned that the best model is not decided by one number. The recommendation also depends on what the final system needs, such as class probabilities and feature importances for the dashboard, and on the trade-off between accuracy and interpretability.

#### Challenges I Faced

1. **The Enrolled class:** Both models performed worst on *Enrolled*, so I had to explain why it is hard to predict after the first semester, and not only report the low F1 score.

2. **Results that change between environments:** The tuned settings changed between machines and library versions, because two values of `C` for Logistic Regression were almost tied. I wrote the analysis so that it does not depend on one exact number, and the team recorded the library versions in `requirements.txt`.

3. **Combining the work of several teammates:** I had to fit my evaluation section into the same notebook as my teammates' models without changing their code, and make sure both models used the same split, `random_state`, and cross-validation.

4. **Explaining the results honestly:** The two models were very close, so I had to choose wording that reflects a small difference and not a large one.

Next time, I would agree on library versions and on the shared evaluation function earlier, so the results are the same on every machine.

#### Use of AI Tools

Claude (Anthropic) was used as a supporting tool to help verify parts of my work. I reviewed the content and checked the results myself, and I am responsible for their accuracy.

---

## Phase 2

### الدانة ال ثنيان

_Generative AI: Model Setup, Prompt Templates and Documentation_

#### What I Learned

During Phase 2, I learned how Generative AI can support an academic advisory dashboard by transforming prediction results and student academic information into clear, actionable briefings. I gained a better understanding of prompt engineering and how the structure of advisor and student templates affects the relevance, clarity, and safety of generated responses.

I also learned the importance of protecting student privacy by limiting the information sent to the language model and avoiding unnecessary sensitive attributes. Reviewing the evaluation outputs helped me understand why generated recommendations must be checked for unsupported assumptions and why human review is necessary before using them in academic advising.

Working on the Generative AI notebook and documentation improved my understanding of the Groq API integration, the evaluation process, and how to document model choices and results clearly.

#### Challenges I Faced

One challenge was reviewing the transition to the Groq-hosted model and making sure the notebook, dependencies, and documentation consistently reflected the final implementation rather than earlier plans.

Another challenge was identifying privacy and reliability issues in the generated outputs. Some responses included sensitive information or assumptions not supported by the student data, so I reviewed the prompt templates and safeguards to encourage recommendations based only on relevant academic information.

I also found it challenging to keep the notebook, prompt design rationale, evaluation results, and project documentation consistent while coordinating updates with the rest of the team. This taught me the importance of careful review, clear documentation, and teamwork when integrating Generative AI into a larger project.

---

### يسرى ال هلال

_Unsupervised Learning: Agglomerative Clustering, Algorithm Comparison, Cluster Visualizations, Integration Strategy_

#### What I Learned

Since I only worked on exploratory analysis in Phase 1, this was actually my first time building a machine learning component from scratch. The biggest takeaway for me was that picking a clustering algorithm is all about the shape of your data, not just what sounds popular. Our dataset has 102 features, and most of them are 0/1 one-hot encoded columns. Because of that, Gaussian Mixture Models didn't fit well (since they assume Gaussian distributions), and DBSCAN struggled because distances start looking pretty much the same across so many binary dimensions. When I tested GMM, its silhouette score was noticeably lower than Agglomerative clustering, which helped me base our choice on actual evidence rather than just theory.

I also realized that choosing the number of clusters (k) is a practical decision, not just a math problem. Technically, k = 2 gave the highest silhouette score, but it only split off a tiny group of around 320 students, which isn't very helpful for academic advisors. Switching to k = 3 revealed a distinct group with roughly an 80% dropout rate, which is way more useful for an early-warning system. It taught me that it's better to openly explain why we didn't follow the "highest score" rule instead of trying to work around it.

Comparing K-Means and Agglomerative clustering also showed me how to look at metrics together rather than in isolation. Their Silhouette, Davies-Bouldin, and WCSS scores were nearly identical, and an Adjusted Rand Index of 0.95 showed that they were finding almost the exact same student groups. Meanwhile, BCubed highlighted an important limitation: the clusters group students by their overall profile, not by whether they drop out, so they can't replace our Random Forest model. Instead, their real value is helping us explain and segment the student population.

Another big lesson was that the "best" model for a real system isn't always the one with the prettiest evaluation metrics. Even though both algorithms performed similarly, K-Means can assign a brand-new student to a cluster on the fly using `predict()`, whereas Agglomerative clustering can't. That practical constraint is the exact reason we went with K-Means for the dashboard.

Working on the visualizations helped me see that PCA and t-SNE answer two very different questions: PCA shows the big-picture structure, while t-SNE does a much better job separating nearby groups, so using both gave a clearer view. When it came to integrating everything, testing showed that feeding the cluster labels into the Random Forest didn't boost its accuracy, so we pivoted and used the clusters for dashboard segmentation and personalizing the AI briefings instead.

Finally, I learned how important it is to be precise with wording. In my first draft, I wrote that k = 3 had "almost the same silhouette" as k = 2, until my teammate Najd caught it and pointed out the actual numbers (0.195 vs. 0.276). Just like in Phase 1, it was a good reminder to double-check that every single sentence matches the real outputs.

#### Challenges I Faced

1. **Collaborating on a single notebook on GitHub:** Having two people edit the same `.ipynb` file at the same time is an easy way to run into merge conflicts. To avoid overwriting each other's work, Najd and I agreed on a clear workflow: her sections went first and mine followed, using structured placeholders so we could work smoothly without stepping on each other's toes.

2. **Getting a modest silhouette score (around 0.2):** At first, seeing a 0.2 felt discouraging and looked like a weak result. After digging into it, I learned this is actually pretty normal for high-dimensional one-hot encoded data, and the clusters were still genuinely meaningful because their underlying profiles and dropout rates were so distinct.

3. **Dealing with different library versions:** My initial run used a newer version of scikit-learn than Google Colab had installed. To make sure everything was reproducible, I re-ran the entire notebook in Colab using Restart & Run All and went back through my write-up to verify that every number still matched the fresh outputs.

4. **Translating cluster stats into plain language:** Turning raw feature averages into labels an advisor can immediately grasp, like "regular students," "mature credited students," and "no-progress students," took a few tries. I had to keep cross-checking every description against the profile table to make sure the summaries stayed accurate without overcomplicating them.

---

### نجد الغانم

_Unsupervised Learning: K-Means Clustering, Cluster Profiles and Integration Test_

#### What I Learned

I learned how to find groups in data when there is no answer to check against. Before clustering, I removed the `Target` column, so the algorithm never saw who dropped out or graduated. Only afterwards did we compare the clusters with the real outcomes. I also learned that K-Means is designed for numeric features, and our data has 14 numeric and 88 binary (0/1) columns. I explained this limitation in the notebook, and I kept K-Means because it can place a new student in a cluster with `predict()`, which the dashboard needs.

Choosing the number of clusters taught me that the highest score is not always the best choice. The silhouette score was highest at k = 2 (0.305), and the course rule says to choose the highest one. But with k = 2, the riskiest group had only a 33% dropout rate. With k = 3, one group appeared with about 80% dropout, which is much more useful for an early-warning system. As a team, we chose k = 3, and I wrote the reason in the notebook.

I learned that a clustering result is not a prediction model. Our clusters describe groups of students, such as regular on-track students, mature transfer / credited students, and no-progress students, but they do not tell us who will drop out. I tested this by adding the cluster label as an extra feature for the Random Forest. To avoid data leakage, K-Means was fitted on training students only, and it was fitted again inside every cross-validation fold. The result was almost identical (macro F1 0.698 without the cluster and 0.697 with it), so the clusters did not help the model.

I also learned what it takes to make my work usable by others. I saved the cluster model together with Aryam's preprocessing step, so it accepts a raw student record, and I checked that it gives the same cluster as the notebook for all 4,424 students. I named each cluster by its characteristics and not by its number, because K-Means numbers can change between runs. I also learned that library versions matter: my scikit-learn version was different from the one in `requirements.txt`, and I had to handle the warnings that came from this.

Finally, I learned to check every sentence against the real output. While reviewing Yusra's sections, I found sentences that did not match the numbers, such as the silhouette change from k = 2 to k = 3, and we fixed them together. I ran every cell myself and checked each output before moving on.

#### Challenges I Faced

1. **Choosing k:** The elbow plot had no clear bend, and the silhouette score preferred k = 2, while usefulness for advisors preferred k = 3. I had to explain this choice clearly instead of simply following one rule.

2. **Making the saved model work for teammates:** The cluster model had to accept a raw student record and use the same preprocessing as the Random Forest. I also had to solve a loading problem, because `data.csv` starts with a hidden BOM character that made a column name unreadable.

3. **Avoiding leakage in the integration test:** It was easy to fit K-Means on all students, but that would leak information into the validation data. I had to re-fit it inside every fold and only assign the validation students to the nearest cluster.

4. **Library versions:** Results and warnings changed between my scikit-learn version and the pinned one. Next time, I would install the pinned versions at the start and run the notebook with them.

5. **Working in a shared notebook as a beginner:** Editing cells in a notebook that Yusra and I both worked on was new to me. I had to learn to edit cells carefully, use Restart & Run All, and keep our sections consistent.

6. **Keeping the text true:** Several sentences described results in a stronger way than the numbers showed. I learned to re-read every statement after each run and correct it.

### اريام الركيان

_Dashboard: Random Forest Pipeline and Student Simulator_

#### What I Learned

In Phase 1, I trained the Random Forest on the preprocessed dataset. In Phase 2, I learned that a trained model is not enough for a real application. The dashboard receives raw values, such as a grade of 13.5, but the model expects 102 scaled and one-hot encoded columns. I learned to join the preprocessing and the model in one scikit-learn `Pipeline`, so the dashboard can send a raw student record and get a prediction. To do this, I had to understand every preprocessing step from Phase 1, including the rare-category grouping and how `academic_progress` is calculated for students with zero enrolled units.

I also learned that "it works" is not the same as "it matches". My task was to make sure the pipeline gives the same results as Phase 1, so I added checks that compare the pipeline's features and test-set predictions with Phase 1 and save the file only if they are identical. The first version did not match, even though the features were the same. The reason was the order of the training rows: Random Forest draws random samples of rows for each tree, so a different row order gives a different model. This showed me how small details affect reproducibility.

Building the Student Simulator taught me to think about the user and about realistic inputs. The suggested design had an attendance slider, but the dataset has no attendance column, so I used academic progress, as the team had agreed in Phase 1. I also made the sliders follow the patterns in the data. For example, a student with no passed units has a grade of 0, so the GPA slider only appears after at least one unit is passed. I also added a warning when the prediction is Enrolled, because it is the weakest class, so advisors do not treat every prediction as certain.

Finally, I learned how my work depends on my teammates' work. The simulator uses the cluster model and profiles from the clustering part, and other pages load my pipeline, so the shared file names and formats had to stay exactly as agreed.

#### Challenges I Faced

1. **Matching Phase 1 exactly:** The pipeline's predictions were different at first. I found that Phase 1 fitted the preprocessing on the training rows in their split order but trained the Random Forest on the rows in their original order, so I fitted each step the same way.

2. **Library versions:** Random Forest results changed between scikit-learn versions, so I ran the pipeline notebook in Google Colab with the version in `requirements.txt` to get the same numbers as Phase 1.

3. **Loading the saved pipeline in other files:** The pipeline uses a custom preprocessing class, so any page that loads it must be able to import `Supervised_Learning/rf_pipeline_utils.py`. This is why the app has to be run from the repository root.

4. **Running the dashboard for the first time:** I had to set up Streamlit on my computer and learn how to run and test the page. At one point the sliders moved but the results did not update, because the app had stopped running, and I learned to check the terminal.

5. **The deadline:** The pipeline was the first deliverable in the Phase 2 timeline, and other members depended on it. I delivered it one day after its deadline. Next time, I would check which files I need from Phase 1 (such as the raw data and the preprocessing notebook) at the very start, so a dependency like this is not delayed.

---

### جمانة العنزي

_Dashboard: Main App, Cohort Clusters, AI Briefings and Deployment_

#### What I Learned

In Phase 1, I trained a model inside a notebook. In Phase 2, I learned that putting models in front of a user is a separate job. The dashboard had to load my teammates' outputs (Aryam's `rf_pipeline.joblib`, Najd's cluster model and profiles, and Aldanah's `genai_utils.py`) and make them work together on the same data. I learned to build on shared files without changing them, and to write one shared module, `dashboard_utils.py`, so every page reads the data, the model, and the filters in the same way.

I learned that a KPI can be correct and still misleading. A dropout rate calculated from a group of only a few students looks as reliable as one calculated from hundreds, so I added the number of students to every bar and hid groups with fewer than 10 students by default. I also scored only the 885 test students from the Phase 1 split, because showing the model's predictions on students it was trained on would make it look better than it is.

Working on the AI Briefings page taught me that privacy is a design decision. The model does not need the full student record, so the page sends only an allow-list of academic fields and leaves out sensitive data such as debtor status, age, and nationality. I also learned to call the API only when the user clicks the button and to keep the result in `st.session_state`, because Streamlit reruns the whole page on every click and could otherwise use up the free quota. Sarah later reviewed the page and strengthened the safe fields and error handling, which showed me the value of a second review on anything that sends data to an external model.

Finally, I learned that "it works on my laptop" is not enough for deployment. The cloud installs exactly what `requirements.txt` says, so every library must be pinned, and scikit-learn has to stay at 1.6.1 because the saved models were created with it. I also learned to keep the API key out of the repository and pass it through Streamlit secrets.

#### Challenges I Faced

1. **Connecting three teammates' work:** My pages depended on the pipeline, the cluster model and profiles, and `genai_utils.py`. I had to follow the agreed file names and formats exactly, and update my pages when those files changed.


2. **Missing libraries and unpinned versions:** When I prepared the deployment, I found that `openai`, `textstat`, and `python-dotenv` were not installed in my environment and had no versions in `requirements.txt`. I installed them, tested the AI Briefings page, and pinned every version so the cloud would install the same ones.

3. **Handling the API key safely:** The first time I tested the briefings locally, the page showed "GROQ_API_KEY is missing" because the `.env` file is not in the repository. I created it locally, and connected the page to Streamlit secrets so the same code works in the cloud without the key ever being committed.

4. **Writing honest labels:** Each chart needed a caption that says what it shows and what it does not show, for example that the rates are associations and not causes, and that the AI text must be reviewed by an advisor before it is used.

---

### ساره الجبرين

_Generative AI: Testing, Evaluation, Template Selection and Ethics_

#### What I Learned

My part was to evaluate the two prompt templates (advisor and student). I tested both on five students and compared the ten generated texts with response length, keyword alignment, Flesch-Kincaid readability, a simulated preference rating, and a qualitative review of relevance, completeness, clarity, personalization, and safety.

The main lesson was that a prompt is not a safety control. Even with clear instructions, some outputs repeated sensitive fields such as debtor status or special educational needs, and one student message called the student a debtor. After we added an allow-list of fields and tightened the prompts, no output mentioned a sensitive term. But in the first re-test, one student message still told the student about a higher probability of dropout, even though the prompt forbade it. The reliable fix was in the code: for the student template, the prediction and probabilities are no longer sent to the model at all. I learned that data a model should not use must never reach it.

I also learned that automatic metrics are only a guide. The keyword metric favors the longer advisor template, and my first version of the metrics had mistakes that I only found by reading the outputs. Reasoning models can also return empty text when their hidden reasoning uses the whole output budget, so I set a reasoning effort and a token limit and added retries.

#### Challenges I Faced

1. **API reliability:** The first model provider returned repeated 503 and 429 errors and had a small daily quota, which blocked the evaluation close to the deadline. We switched to Groq (`openai/gpt-oss-20b`) and regenerated all ten outputs so that every result comes from one model.

2. **Empty responses:** The new model sometimes returned empty text. I fixed this with a lower reasoning effort, a larger token limit, and retries.

3. **Fair comparison of two different templates:** The templates have different audiences and word limits, so I adjusted the length metric to each template's own range and explained that the keyword metric is biased against the student template.

4. **Repeated testing:** The mitigation test needed two rounds, because the first one revealed a new problem. I kept both runs and explained them in the notebook and in `evaluation_outputs/README.md`.


Next time, I would test the API provider and its limits on the first day, and start the safety check of generated texts earlier.

#### Use of AI Tools

Claude (Anthropic) provided limited assistance with planning the evaluation and reviewing some code and written sections. I independently ran and tested the code, verified the generated results, and reviewed and edited the final work. I am responsible for the accuracy of my work. Further details are included in the AI Tools Disclosure in the README.