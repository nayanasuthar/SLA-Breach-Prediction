\# Customer Support SLA Breach Prediction



An end-to-end Data Science and Machine Learning project that analyzes customer support tickets and predicts the likelihood of an SLA breach.



\## Project Overview



This project explores customer support ticket data to identify patterns associated with delayed ticket resolution. It uses data analysis, machine learning, and business intelligence to build an early-warning prototype for SLA breach risk.



\*\*Important:\*\* This project uses a public synthetic dataset. The 24-hour SLA is an illustrative assumption, not an actual company policy.



\## Project Background



This project was independently developed during my Data Science internship at PropelSaga.



During my internship, I gained an understanding of business operations and customer support workflows. Using that business understanding as inspiration, I developed an end-to-end Customer Support SLA Breach Prediction project to apply my Data Science and Machine Learning skills to a practical business problem.



\*\*Dataset Disclaimer:\*\* This project uses a publicly available synthetic customer support dataset. No internal, confidential, or proprietary PropelSaga data was used. The project is an independent learning and portfolio project and is not an official PropelSaga product or deployment.



\## Objectives



\- Analyze customer support ticket data.

\- Identify factors associated with SLA breaches.

\- Build and evaluate machine learning classification models.

\- Develop an interactive SLA risk prediction application.

\- Create a Power BI dashboard to visualize operational insights.



\## Tools \& Technologies



\- Python

\- Pandas and NumPy

\- Matplotlib and Seaborn

\- Scikit-learn

\- SQLite

\- Streamlit

\- Power BI

\- Git and GitHub



\## Machine Learning



Models explored:

\- Logistic Regression

\- Decision Tree

\- Random Forest



A chronological evaluation approach was used to better simulate predictions on future tickets.



The selected Logistic Regression model was evaluated using a 0.35 classification threshold.



| Metric | Result |

|---|---:|

| Accuracy | 62.38% |

| Precision | 55.91% |

| Recall | 93.50% |

| F1-score | 69.98% |



The threshold prioritizes recall to reduce missed SLA breaches, at the cost of more false-positive warnings.



\## Project Deliverables



\- Exploratory data analysis and data cleaning

\- Machine learning model development and evaluation

\- Interactive Streamlit prediction application

\- Power BI analytics dashboard



\## Live Application



\[Open the SLA Breach Prediction App](https://sla-breach-prediction-tsnjadegy5pjxprqimw6vv.streamlit.app/)



\## Dataset



Source: \[Datanemics – Customer Support Tickets](https://datanemics.com/datasets/support-tickets/)



The dataset is synthetic and available under CC0.



\## Limitations



\- The dataset is synthetic and may not represent real business operations.

\- The 24-hour SLA threshold is illustrative.

\- Unresolved tickets were excluded from historical outcome-based model training.

\- False-positive predictions require human review.

\- The model is a prototype and is not production-ready.



\## Future Improvements



\- Improve model generalization and predictive performance.

\- Explore additional features and model tuning.

\- Evaluate the model on real-world support data.

\- Improve prediction reliability and operational usefulness.



\## Author



Created as a hands-on Data Science and Machine Learning portfolio project.

