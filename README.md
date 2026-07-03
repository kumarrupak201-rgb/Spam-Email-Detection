# 📧 Intelligent Spam Email Detection using Natural Language Processing and Machine Learning

An end-to-end NLP and Machine Learning project that classifies SMS messages as **Spam** or **Ham (Not Spam)**. The project includes data preprocessing, exploratory data analysis, feature engineering using TF-IDF, model comparison, and deployment through a Streamlit web application.

---

## 🚀 Features

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- NLP Text Preprocessing
- TF-IDF Feature Extraction
- Comparison of Multiple Machine Learning Models
- Hyperparameter Tuning
- Streamlit Web Application for Real-Time Prediction

---

## 📂 Dataset

**SMS Spam Collection Dataset**

- Total Messages: **5,572**
- Classes:
  - Ham (Not Spam)
  - Spam

Dataset Source:
https://archive.ics.uci.edu/ml/datasets/sms+spam+collection

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- NLTK
- Scikit-learn
- Streamlit
- Pickle

---

## 📊 Exploratory Data Analysis

The dataset was analyzed to understand:

- Spam vs Ham distribution
- Character count
- Word count
- Sentence count
- Word frequency analysis
- Word Clouds
- Correlation between text features

---

## 📝 NLP Preprocessing

The following preprocessing steps were performed:

- Lowercase conversion
- URL removal
- Email removal
- Number removal
- Punctuation removal
- Stopword removal
- Porter Stemming

---

## ⚙️ Feature Engineering

TF-IDF Vectorization was used to convert text into numerical feature vectors for machine learning.

---

## 🤖 Machine Learning Models

The following models were trained and compared:

- Multinomial Naive Bayes
- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors
- Linear Support Vector Machine

The best-performing model was selected based on evaluation metrics.

---

## 📈 Evaluation Metrics

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
- ROC Curve
- Precision-Recall Curve

---

## 📁 Project Structure

```
Spam-Email-Detection/
│
├── app.py
├── Spam_Email_Detection.ipynb
├── spam.csv
├── processed_spam.csv
├── model.pkl
├── vectorizer.pkl
├── model_results.csv
├── requirements.txt
├── README.md
└── images
```

---

## 🚀 How to Run the Project

Follow the steps below to run this project on your local machine.

## 1. Clone the Repository

```bash
git clone https://github.com/kumarrupak201-rgb/Spam-Email-Detection-NLP.git
```

Navigate to the project directory:

```bash
cd Spam-Email-Detection-NLP
```

---

## 2. Create a Virtual Environment (Recommended)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Required Libraries

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 4. Download the Dataset

Download the **SMS Spam Collection Dataset** from the UCI Machine Learning Repository:

https://archive.ics.uci.edu/ml/datasets/sms+spam+collection

Save the dataset as:

```
spam.csv
```

Place it inside the project folder.

---

## 5. Run the Jupyter Notebook

Open Jupyter Notebook or JupyterLab.

Run the notebook:

```
Spam_Email_Detection.ipynb
```

Execute all cells from top to bottom.

The notebook will:

- Clean the dataset
- Perform Exploratory Data Analysis (EDA)
- Preprocess the text
- Extract TF-IDF features
- Train multiple Machine Learning models
- Compare model performance
- Save the trained model (`model.pkl`)
- Save the TF-IDF vectorizer (`vectorizer.pkl`)

After successful execution, the following files will be generated automatically:

```
model.pkl
vectorizer.pkl
processed_spam.csv
model_results.csv
```

---

## 6. Run the Streamlit Application

After the notebook has finished executing and the model files have been created, open a terminal in the project folder and run:

```bash
streamlit run app.py
```

The application will start locally.

You should see something similar to:

```
Local URL: http://localhost:8501
```

Open this URL in your browser if it does not open automatically.

---

## 7. Test the Application

Try the following example messages.

### Example 1 (Spam)

```
Congratulations!

You have won a FREE iPhone.

Click the link below to claim your prize.
```

Expected Output:

```
Prediction: SPAM
```

---

### Example 2 (Ham)

```
Hi Rahul,

Are we still meeting tomorrow at 10 AM?

Please bring the project report.
```

Expected Output:

```
Prediction: HAM
```

---

## Project Structure

```
Spam-Email-Detection-NLP/
│
├── Spam_Email_Detection.ipynb
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── spam.csv
├── processed_spam.csv
├── model.pkl
├── vectorizer.pkl
├── model_results.csv
└── images/
```

---

## Troubleshooting

### ModuleNotFoundError

Install missing packages:

```bash
pip install -r requirements.txt
```

---

### NLTK Error

If NLTK resources are missing, run:

```python
import nltk

nltk.download("stopwords")
```

---

### FileNotFoundError: model.pkl

Run the notebook completely before launching the Streamlit application.

The notebook generates:

- `model.pkl`
- `vectorizer.pkl`

---

### Streamlit Command Not Found

Install Streamlit:

```bash
pip install streamlit
```

Then run:

```bash
streamlit run app.py
```

---

## Requirements

- Python 3.10 or above
- Jupyter Notebook
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- NLTK
- WordCloud


## 📌 Results

- Successfully built an end-to-end spam message classification system.
- Compared six machine learning models.
- Achieved high classification performance using TF-IDF features.
- Developed a Streamlit application for real-time prediction.

---

## 🔮 Future Improvements

- Email attachment analysis
- Deep Learning (LSTM/Bi-LSTM)
- Transformer-based models (BERT)
- Deployment on Streamlit Community Cloud

---

## 👨‍💻 Author

**Rupak Kumar**

M.Tech, Civil Engineering  
Indian Institute of Technology Kanpur

GitHub: https://github.com/kumarrupak201-rgb

