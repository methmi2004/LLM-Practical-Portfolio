# Sentiment Analysis Using Traditional Machine Learning



## 1\. Project Overview



This project focuses on performing sentiment analysis using traditional machine learning techniques and Natural Language Processing (NLP).

The main objective is to classify text reviews into two sentiment categories:

* **Positive (1):** Reviews that express positive opinions or feelings.
* **Negative (0):** Reviews that express negative opinions or feelings.

This practical exercise demonstrates basic NLP tasks, including text preprocessing, text exploration, Bag of Words (BoW) representation, machine learning model training, and model evaluation.



## 2\. Objectives



The main objectives of this practical are:

* Understand the basic concepts of Natural Language Processing (NLP).
* Load and explore a labelled text dataset.
* Perform text preprocessing techniques.
* Identify frequently occurring words in positive and negative reviews.
* Convert text data into numerical features using the Bag of Words technique.
* Train a traditional machine learning model for sentiment classification.
* Evaluate the model using different performance metrics.
* Test the trained model using new sentences.
* 

## 3\. Technologies and Libraries Used



The project was developed using Python and Jupyter Notebook.



|Technology / Library|Purpose|
|-|-|
|Python|Main programming language|
|Jupyter Notebook|Writing and executing Python code|
|Pandas|Loading, organizing, and manipulating datasets|
|NumPy|Numerical operations|
|NLTK|Natural Language Processing tasks|
|Scikit-learn|Text vectorization, model training, and evaluation|
|Matplotlib|Creating data visualizations|
|Seaborn|Creating statistical visualizations|
|Regular Expressions (re)|Removing unnecessary characters and punctuation|

## 

## 4\. Dataset Description



This project uses the **Sentiment Labelled Sentences Dataset** from the UCI Machine Learning Repository.

Dataset link: https://archive.ics.uci.edu/dataset/331/sentiment%2Blabelled%2Bsentences

The dataset contains customer reviews collected from three different sources:

1. Amazon product reviews
2. IMDb movie reviews
3. Yelp restaurant reviews





The dataset includes two main columns:

|Column|Description|
|-|-|
|Review|The original text sentence or customer review|
|Sentiment|The sentiment label (0 = Negative, 1 = Positive)|



Each source contains 500 positive and 500 negative sentences.

## 

## 5\. Project Implementation

### 

### 5.1 Importing Libraries



The required Python libraries were imported to perform data processing, visualization, machine learning, and model evaluation.



### 5.2 Loading the Dataset



The three text files (Amazon, IMDb, and Yelp) were loaded into separate Pandas DataFrames.

The datasets were then combined into one DataFrame using the `pd.concat()` function.

The combined dataset was examined using:

* `head()` to display the first few records.
* `shape` to identify the number of rows and columns.
* `value\\\_counts()` to examine the distribution of sentiment labels.



### 5.3 Text Preprocessing



Text preprocessing was performed to clean the original reviews and prepare them for machine learning.

The following preprocessing steps were applied:

1. **Lowercasing:** Converted all text into lowercase letters.
2. **Removing unnecessary characters:** Removed punctuation and unnecessary special characters.
3. **Removing extra whitespace:** Removed unnecessary spaces between words.
4. **Creating a clean-text column:** Stored the processed reviews in a new column named `clean\\\_text`.

The original reviews and cleaned reviews were compared to understand the changes made during preprocessing.



### 5.4 Text Exploration



The dataset was explored to understand the characteristics of positive and negative reviews.

The following activities were performed:

* Separated positive and negative reviews.
* Examined examples from both sentiment categories.
* Counted the number of positive and negative reviews.
* Identified frequently occurring words in the dataset.
* Compared frequently occurring words in positive and negative reviews.
* Used visualizations to understand the sentiment distribution.



### 5.5 Splitting the Dataset



The dataset was divided into training and testing sets using the `train\\\_test\\\_split()` function from Scikit-learn.

The dataset was divided as follows:

* **80% Training Data:** Used to train the machine learning model.
* **20% Testing Data:** Used to evaluate the trained model.

The `stratify` parameter was used to maintain the original sentiment distribution in both sets.



### 5.6 Bag of Words (BoW) Representation



The Bag of Words technique was used to convert text reviews into numerical representations.

Machine learning algorithms cannot directly understand raw text. Therefore, text data must be converted into numerical features.

The `CountVectorizer()` function from Scikit-learn was used to:

* Identify unique words in the training data.
* Create a vocabulary.
* Count the occurrences of words in each review.
* Convert reviews into numerical feature vectors.

The vectorizer was fitted using the training data and then applied to the testing data.



### 5.7 Machine Learning Model Training



The Linear Support Vector Classification (LinearSVC) algorithm was selected to perform sentiment classification.

The model was trained using the Bag of Words representations of the training reviews.

After training, the model was used to predict the sentiment labels of the testing reviews.



### 5.8 Model Evaluation



The trained model was evaluated using the following performance metrics:

|Evaluation Metric|Description|
|-|-|
|Accuracy|Measures the overall percentage of correct predictions|
|Precision|Measures how many predicted positive reviews were actually positive|
|Recall|Measures how many actual positive reviews were correctly identified|
|F1-score|Represents the balance between precision and recall|

A classification report was generated to display the evaluation metrics.

A confusion matrix was also created using Seaborn to visualize the correct and incorrect predictions.



### 5.9 Testing with New Sentences



Finally, the trained model was tested using new sentences that were not included in the original dataset.

The new sentences were cleaned using the same preprocessing steps and converted into numerical representations using the previously trained CountVectorizer.

The trained LinearSVC model then predicted whether each sentence expressed a positive or negative sentiment.



## 6\. Results and Evaluation



The model performance was evaluated using the testing dataset.



**Actual model results:**

|Evaluation Metric|Result|
|-|-|
|Accuracy|0.8054545454545454|
|Precision|0.8079710144927537|
|Recall|0.8050541516245487|
|F1-score|0.8065099457504521|

## 

## 7\. Project Structure

The project directory is organized as follows:

```text
PUSL3205\\\_Lab01/
│
├── dataset/
│   ├── amazon\\\_cells\\\_labelled.txt
│   ├── imdb\\\_labelled.txt
│   ├── yelp\\\_labelled.txt
│
│
├── notebooks/
│   └── Lab\\\_01\\\_Sentiment\\\_Analysis.ipynb
│
└── README.md
```

## 

## 8\. Key Learning Outcomes

Through this practical exercise, the following concepts were learned:



* Understanding the basic concepts of Natural Language Processing.
* Loading and combining multiple text datasets.
* Performing text preprocessing using Python.
* Exploring positive and negative text reviews.
* Identifying frequently occurring words.
* Converting text into numerical features using Bag of Words.
* Training a traditional machine learning classification model.
* Evaluating model performance using Accuracy, Precision, Recall, and F1-score.
* Using a trained model to predict the sentiment of new sentences.



## 9\. Conclusion



This practical exercise provided an introduction to sentiment analysis using traditional machine learning techniques.

The project demonstrated the main stages of an NLP workflow, starting from dataset loading and text preprocessing to feature extraction, model training, and evaluation.

The LinearSVC algorithm was used to classify reviews into positive and negative sentiment categories. The practical also demonstrated how new sentences can be processed and classified using a trained machine learning model.

Overall, this exercise helped develop a basic understanding of how Natural Language Processing and traditional machine learning techniques can be used to analyse text data.

