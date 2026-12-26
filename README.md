Support Ticket Classification

Overview
This project uses Machine Learning and NLP to classify customer support tickets and predict their priority levels.

Dataset
Customer Support Ticket Dataset
- Total records: 8,469
- Ticket categories: 5
- Priority levels: 4 (Critical, High, Medium, Low)

Technologies Used
- Python
- Pandas
- Scikit-learn
- TF-IDF
- Logistic Regression
- Matplotlib

Project Workflow
1. Data inspection
2. Data cleaning
3. Text preprocessing
4. Ticket category classification
5. Priority classification
6. Model evaluation
7. Ticket prediction
8. Data visualization

Model Performance
- Category classification accuracy: 21.07%
- Priority classification accuracy: 48.35%

The models require further improvement, especially for balanced classification across categories.

How to Run

Install dependencies:

pip install -r requirements.txt

Run ticket prediction:

python src/ticket_prediction.py

Output
- Ticket category prediction
- Ticket priority prediction
- Priority distribution chart
- Category distribution chart