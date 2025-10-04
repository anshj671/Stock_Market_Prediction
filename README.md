# Stock Market 

Target: Artificial Intelligence journal [link](https://docs.google.com/spreadsheets/d/12j01rtN6pbOKybXzvABCTssoVdeG-Fxki3ZVAOTSq-c/edit#gid=1140775616)

[OverLeaf Latex](https://www.overleaf.com/project/65f8adcca732008d497ba8cc) | [Meeting Guidelines](https://docs.google.com/document/d/1ogRy9v5nPdGfNsIqsoRxBGxaHifmu7xXGjRd0MUOqI8/edit)

Proposed Model: 
1) XML(Muli Model containing XGBOOST, MLP, LSTM) - A model which consist of our best algorithms[XGBoost, MLP, LSTM] in one ensembled algorithm[XML] such that it increases model complexity to increase accuracy and reduce error metrics.
2) XML_Hybrid_Forecasting - A model with XML algorithm but combined with CNN to extract features from the time series data and processes image data with convolutional layers followed by pooling and dense layers.

   *S&P 500 Index (^GSPC): Measures performance of 500 large US companies; influences global markets, including India.

   *NASDAQ Composite (^IXIC): Tracks tech stocks; indicates tech sector trends which can impact global markets.

   *FTSE 100 Index (^FTSE): Reflects UK market performance; affects global investor sentiment and can influence Indian markets.

   *GDP Data: Shows overall economic health; higher GDP growth typically boosts stock prices.

   *Inflation Data (CPI): Measures price level changes; high inflation can lead to higher interest rates and lower stock prices.

   *Unemployment Data: Indicates economic health; high unemployment can signal economic problems, affecting stock prices negatively.

3) EXP Extrapolation Technique (2 layer LSTM) - Aims to predict stock prices using various machine learning models, combining their forecasts to improve accuracy, and extends the forecast to the next 3 days. The workflow includes data collection, preprocessing, model training, and prediction, with an additional step for extrapolation forecasting.

   1 LSTM Layer is used for prediction of stock market prices and 2 LSTM Layer is user for forecasting of stocck market prices.

   Historical Stock Prices: Fetches historical stock price data for the Nifty India index (^NSEI) and other major indices (S&P 500, Nasdaq, FTSE 100) using Yahoo Finance.
Economic Indicators: Retrieves economic indicators including GDP, inflation (CPI), and unemployment rate from FRED (Federal Reserve Economic Data).

Algoritm type:
CNN, Linear Regression

Datasets Used
1) Apple
2) HKEX [Hongkong Stock Exchange]
3) NSEI [Nifty India]
4) IXIC [Nasdaq]

   
#### References
Please read `Naming Convention` in this `README.md` before you work on any of these folders/files.

1 [Google Drive](https://drive.google.com/drive/folders/1sKF9lG0wm83hEK_tE4Q5qxbp7SvSoXjJ) for docs

2 [Drive Location for Papers of Related Work](https://drive.google.com/drive/folders/1asmYt1pRfM7_AcXvNc5D5kBgIodNO0FM)

3 [Related Works](https://docs.google.com/spreadsheets/d/1KWpKWxl41BaLnInYO1zNZTfca2WGLh_V/edit?usp=drive_web&ouid=104613859561678352384&rtpof=true) 

Update the `Related Works` in this README before updating the sheet. Follow the [rules](https://docs.google.com/document/d/1_kGMcy5ILWHDtI7YqfuFGZl5bnOqi34WHpl1e_GihdE/edit) while filling this sheet.

4 [Results](https://github.com/leninworld/stock_prediction_srm_2024/blob/main/test1/test.ipynb) [Copy from [Results template](https://docs.google.com/spreadsheets/d/1Oa-86WlDJYPJIiNM48aJDW8wXDMzkrQ9CEZNMdb8gsk/edit#gid=496747564) to start with and placed it in [Google Drive](https://drive.google.com/drive/folders/1iONUG8M4HYN2au5M4l3GynuteSnRxcaI)]

5 [Google Drive to keep datasets]([https://drive.google.com/drive/folders/1dehUijOoEzjyvRSghyKQ0SrreuaQ7VAI](https://drive.google.com/drive/folders/1PDPkM_n5_sDVk8ork8iem35cHcHNC5zY))
  [Dataset-1](https://drive.google.com/file/d/1OVqzJPx4zj1SUP5h49s2mq3I1V2PJnGe/view?usp=sharing)
  [Dataset-2](https://drive.google.com/file/d/1yF2rUTcJ-epjPSPkC9J_cUv8pyoQ82gA/view?usp=sharing)
  [Dataset-3](https://drive.google.com/file/d/1ufKS-q-ZUbEkqhWOxkP9DwLkMz0Y8NZx/view?usp=sharing)
  [Dataset-4](https://drive.google.com/file/d/10m1I14ku6XwjjdmVsl9aoOvb6mfAWrKQ/view?usp=sharing)

6 [Google Drive -> Results screenshots](https://drive.google.com/drive/folders/1_OLdulOiwMX_MoXyQ6efzM6MO2lJBHnD)

#### Supporting Docs
1. [Getting Started in Research / Research Focus](https://docs.google.com/document/d/1dDHKlv6a-7JldrsCaj7PShCilOsZOf7A0bP63i-k1rA/edit)

2. [Research Paper Writing Guidelines](https://docs.google.com/document/d/1vc9HRzuDVTnC2EqWubcr-Lz2rf_9Jowf0ejHJ5aNolc/edit#)

3. [Brainstorming Ideas for Research Paper / Research contribution of a paper](https://docs.google.com/document/d/1j9vxK1BPQK7ZCLWLDQyv7W6oTpTpzbxz63LJHKJZgqA/edit)

4. [Few points for dataset repositories](https://docs.google.com/document/d/10V6Ffyz7RzyoTZsGFp5YqBUqLsUzcl_wpg7irJhUa2A/edit)

5. [Google Doc](https://docs.google.com/document/d/1xzuPzjipXPCVGZEUh0VOo1C2FUvbH7wlPxL6LtIYHjY/edit?pli=1#heading=h.oantbixwun04) for Recommended books/courses for Data Science
#### Potential Dataset

First column named `Dataset` should put the link to the website such as Kaggle where dataset resides. For the third column named `Google Drive Folder`, update the google drive folder link to each of the sub-folders specific to each of the datasets (e.g., `Dataset1_India_food_production`, `Dataset2_Australia_food_production`) in the following table. The sub-folders should be created under the Google Drive folder mentioned in `Reference` (See `5` in `Reference`) as long as it it is in <= 2 GBs size.  If the actual data is huge, then preprocess, extract features, and save this intermediate data (in <= 2 GBs size) in the Google Drive. Your notebooks should read data from the following Google Drive folders in column `Google Drive Folder`.


| Dataset  | Size | Google Drive Folder |Comments |
| ------------- | ------------- | ------------- | ------------- |
|[Dataset 1](https://linktoweb.com) | 11007 data points  | [AAPL](https://drive.google.com/file/d/1OVqzJPx4zj1SUP5h49s2mq3I1V2PJnGe/view?usp=sharing) | |
|[Dataset 2](https://linktoweb.com) | 9538 data points | [HKEX](https://drive.google.com/file/d/1yF2rUTcJ-epjPSPkC9J_cUv8pyoQ82gA/view?usp=sharing) | |
|[Dataset 3](https://linktoweb.com) | 4173 data points | [NSEI](https://drive.google.com/file/d/1ufKS-q-ZUbEkqhWOxkP9DwLkMz0Y8NZx/view?usp=sharing) | |
|[Dataset 4](https://linktoweb.com) | 13495 data points | [IXIC](https://drive.google.com/file/d/10m1I14ku6XwjjdmVsl9aoOvb6mfAWrKQ/view?usp=sharing) | |


### Notebooks
The following links should take to the notebooks stored in this git repo. Please read [Notebooks](https://docs.google.com/document/d/1iDh04zlQJ6_Dr0i97IVMUcpIi6rxkv5XSFNP4F7rsqI/edit#heading=h.kpwvx4omtain) checklist before creating them.

#### Notebook for Dataset 1 [AAPL]
[Dataset1 - Notebook](https://github.com/leninworld/stock_prediction_srm_2024/blob/main/AAPL%20%5BAPPLE%20Company%5D/Notebook_aapl_test_v0.ipynb)
#### Notebook for Dataset 2 [HKEX]
[Dataset2 - Notebook](https://github.com/leninworld/stock_prediction_srm_2024/blob/main/HKEX%20%5B%20Hongkong%20Stock%20Exchange%5D/Notebook_HSI_test_v0.ipynb)
#### Notebook for Dataset 3 [NSEI]
[Dataset3 - Notebook](https://github.com/leninworld/stock_prediction_srm_2024/blob/main/NSEI%20%5BNIFTY%20INDIA%5D/Notebook_nsei_test_v0.ipynb)
#### Notebook for Dataset 4 [IXIC]
[Dataset4 - Notebook](https://github.com/leninworld/stock_prediction_srm_2024/blob/main/IXIC%20%5BNASDAQ%5D/Notebook_ixic_test_v0.ipynb)

 ## Potential Algorithms
Note that these are some of suggestions for baseline algorithms to get started which will be used to be compared with your proposed approach/algorithm. For your proposed algorithm, there can be potentially other approaches that include but are not limited to deep neural networks (Transformers, LSTM, RNN), Graph Theory based approaches, Contextual Graph approaches, Hybrid approaches. You may want to read existing research papers (including all papers published in the last five years related to this topic).
### For Regression based problems where output is a numerical value
- [Linear Regression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html)
- [Support Vector Regressor](https://scikit-learn.org/stable/modules/generated/sklearn.svm.SVR.html)
- [Decision Tree Regressor](https://scikit-learn.org/stable/modules/tree.html#regression)
- [K-Nearest Neighbors (KNN)](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.KNeighborsRegressor.html)
- [XGBoost](https://xgboost.readthedocs.io/en/stable/) | [link](https://machinelearningmastery.com/xgboost-for-regression/)
- [Multi-layer Perceptron](https://scikit-learn.org/stable/modules/generated/sklearn.neural_network.MLPRegressor.html)
### For Classification based problems where predicated label is a categorical value
- [Logistic regression](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html)
- [Support Vector Machine](https://scikit-learn.org/stable/modules/svm.html)
- [KNN](https://scikit-learn.org/stable/modules/neighbors.html)
- [Naive Bayes](https://scikit-learn.org/stable/modules/naive_bayes.html)
- [Random Forest](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html)
- [Multi-layer Perceptron](https://scikit-learn.org/stable/modules/generated/sklearn.neural_network.MLPClassifier.html)
- [Batch Run Top Classifiers all-at-once](https://scikit-learn.org/stable/auto_examples/classification/plot_classifier_comparison.html)


## Evaluation metrics

### Classification based evaluation metrics
- [Accuracy](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html)
- [Precision](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_score.html)
- [Recall](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.recall_score.html)
- [F1-score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html)
- [ROC](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.roc_curve.html)
- [AUC](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.auc.html)
- [Confusion matrix](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html)
- [classification report](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.classification_report.html)

### Regression based evaluation metrics
- [Mean absolute error](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_absolute_error.html)
- [Mean square error](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.mean_squared_error.html)
- [RMSE](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.root_mean_squared_error.html)
- [R-Squared](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.r2_score.html)


### Timelines:
 Approximation timeline : (01-March-2024 - 15-June-2024 )
  
| Milestone  | Timeline | Contributors |
| ------------- | ------------- | ------------- |
| Date Preprossing   | (01-March-2024 - 20-March-2024) | Dwij Bishnoi (Primary)  |
| Researching different Neural Networks | (21-March-2024 - 30-March-2024)  | Neel Bishnoi (Primary)  |
| Related Work Google Sheet update |  |Prasham Jain(Primary)  |
| Baseline Experiments | (01-April-2024 - 30-April-2024)| Neel Bishnoi  (Primary), Prasham Jain, Dwij Bishnoi  |
| Proposed algorithm and Evaluation | (01-May-2024 - 31-May-2024) | Prasham Jain (Primary), Dwij Bishnoi, Neel Bishnoi |
| Result and changes execution | (01-June-2024 - 15-June-2024) | Dwij Bishnoi (Primary), Prasham Jain    |
| Latex overleaf initial writing| (01-August-2024 - 07-August-2024)  | Dwij Bishnoi (Primary), Prasham Jain |
| Research Paper writing| (07-August-2024 - 15-August-2024)  | Dwij Bishnoi (Primary), Prasham Jain |
  

### Sample Code notebooks

[Sample Notebook with code](https://github.com/leninworld/lights_research_notebook_templates)

### Related Works
 
1. [Applications of deep learning in stock market
prediction: recent progress](https://arxiv.org/pdf/2003.01859.pdf)

2. [Stock Market Prediction Using Machine Learning Techniques](https://www.researchgate.net/profile/Mehak-Usmani-2/publication/367044423_Stock_Market_Prediction_Using_Machine_Learning_Techniques/links/63bee3c6a99551743e5d7ae1/Stock-Market-Prediction-Using-Machine-Learning-Techniques.pdf)

3. [Machine Learning Stock Market Prediction Studies: Review and
Research DirectionsResearch Directions](https://scholarworks.lib.csusb.edu/cgi/viewcontent.cgi?article=1435&context=jitim)

4. [Stock Market Prediction Using Machine Learning](https://www.researchgate.net/publication/328930285_Stock_Market_Prediction_Using_Machine_Learning)

5. [Deep learning for stock market prediction](https://www.proquest.com/docview/2430189026?sourcetype=Scholarly%20Journals)

6. [Stock market prediction using machine learning techniques: a decade survey on methodologies, recent developments, and future directions](https://www.mdpi.com/2079-9292/10/21/2717)

7. [Stock market prediction using machine learning classifiers and social media, news](https://link.springer.com/article/10.1007/s12652-020-01839-w)

8. [Stock Market Forecasting Using Machine Learning Algorithms](http://masters.donntu.ru/2015/fknt/pozhydaev/library/article3.pdf)

9. [A Machine Learning Model for Stock Market
Prediction](https://arxiv.org/ftp/arxiv/papers/1402/1402.7351.pdf)

10. [Stock price prediction using DEEP learning algorithm and its
comparison with machine learning algorithms](https://www.researchgate.net/profile/Gholamreza-Mansourfar-2/publication/337735594_Stock_price_prediction_using_DEEP_learning_algorithm_and_its_comparison_with_machine_learning_algorithms/links/5e995014299bf13079a1f806/Stock-price-prediction-using-DEEP-learning-algorithm-and-its-comparison-with-machine-learning-algorithms.pdf)

11. [Stock_Market_Prediction_Using_LSTM_Recurrent_Neural_Network](https://www.researchgate.net/publication/340636297_Stock_Market_Prediction_Using_LSTM_Recurrent_Neural_Network)

12. [Stock closing price prediction using machine learning techniques](https://www.researchgate.net/publication/340698512_Stock_Closing_Price_Prediction_using_Machine_Learning_Techniques)

13. [An innovative neural network approach for stock market prediction](https://link.springer.com/article/10.1007/s11227-017-2228-y)

14. [Stock Market Analysis: A Review and Taxonomy of
Prediction Techniques](https://www.mdpi.com/2227-7072/7/2/26/pdf)

15. [A comprehensive evaluation of ensemble learning for stock-market prediction](https://journalofbigdata.springeropen.com/articles/10.1186/s40537-020-00299-5)

16. [CNNpred-CNN-based-stock-market-prediction-using-a-diverse-set-of-variables](https://www.researchgate.net/profile/Ehsan-Hoseinzade/publication/331911968_CNNpred_CNN-based_stock_market_prediction_using_a_diverse_set_of_variables/links/5cb07442299bf120975fd0fd/CNNpred-CNN-based-stock-market-prediction-using-a-diverse-set-of-variables.pdf)

17. [A graph-based CNN-LSTM stock price prediction algorithm with leading indicators](https://link.springer.com/article/10.1007/s00530-021-00758-w)

18. [Forecasting stock prices with a feature fusion LSTM-CNN model using different representations of the same data](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0212320)

19. [A CNN-BiLSTM-AM method for stock price prediction](https://link.springer.com/article/10.1007/s00521-020-05532-z)

20. [Predicting the daily return direction of the stock market using hybrid machine learning algorithms](https://link.springer.com/article/10.1186/s40854-019-0138-0)
 
### Collaborators

Prasham Jain / prashamjain94@gmail.com
  
Dwij Bishnoi / dwijbishnoidb@gmail.com
 
Neel Bishnoi / bishnoin436@gmail.com

Surya (@surya-lights)

Lenin Mookiah

Bakkia

## Miscellaneous

### Naming convention
- When creating a new folder or notebook use some naming convention such as <Dataset1_Data> <Dataset1_Notebook.ipynb>
- Use `camelCase`

Examples:

   - Dataset1_Notebook_SVMonly.ipynb
   - Dataset1_Notebook_AllOtherModels.ipynb
   - Dataset1_Food_Production
   - Dataset1_Results_Screenshots_SVMonly.ipynb
   - Dataset1_Results_AllOtherModels.ipynb

## Additional Links


1. [Data repositories for dataset search - Google Docs](https://docs.google.com/document/d/10V6Ffyz7RzyoTZsGFp5YqBUqLsUzcl_wpg7irJhUa2A/edit)

2. [Python Basics Mini-Projects](https://drive.google.com/drive/folders/1476GpVUCjqG6b2tPr_5gRavgHK5hE8gY) if you want to brush up or freshly learn Python skills quickly

3. [Jenni AI Writing Assistant / / English Correction](https://jenni.ai/)

4. [Chat GPT Writing Assistant / English correction](https://chat.openai.com/)

5. [Google Doc for English Correction](https://support.google.com/docs/answer/57859?hl=en&co=GENIE.Platform%3DDesktop)

6. [Google Doc - Latex Writing](https://docs.google.com/document/d/1Uvf6eaRHl5U2Fb01JFbQEo3Nso-LhUOspBdQWfZgUbI/edit#heading=h.mq7i9vkiua97)

7. [Convert HTML to PDF](https://docs.google.com/document/d/1IEhezceQNwOk2DLbqO1xZs51CZ_bRf-Q0vZ3zoAK6FA/edit)
| [video](https://drive.google.com/file/d/1rIA93OQgzsPWl9ZMZu7IZK3nGvgKKPpv/view?usp=drive_link)

8. [Notebook Checklist](https://docs.google.com/document/d/1iDh04zlQJ6_Dr0i97IVMUcpIi6rxkv5XSFNP4F7rsqI/edit)

