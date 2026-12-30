import pandas as pd
import matplotlib.pyplot as plt
# 이전 소스의 get_human_dataset() 및 get_new_feature_name_df() 재사용
from sklearn.ensemble import GradientBoostingClassifier
import time
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score, f1_score, roc_auc_score
import warnings
from xgboost import XGBClassifier
from xgboost import plot_importance
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

# 평가 지표
def evaluate_model(y_test, pred=None, pred_prob=None):
    # 혼동행렬 계산하는 함수
    confusion = confusion_matrix(y_test, pred)
    # 정확도 계산하는 함수
    accuracy = accuracy_score(y_test, pred)
    # 정밀도 계산하는 함수
    precision = precision_score(y_test, pred)
    # 재현율 계산하는 함수
    recall = recall_score(y_test, pred)
    # f1-score 계산하는 함수
    f1 = f1_score(y_test, pred)
    # roc-auc score 계산하는 함수
    roc_auc = roc_auc_score(y_test, pred_prob)
    
    print(f"오차 행렬(Confusion Matrix):\n {confusion}\n 정확도: {round(accuracy, 4)}, 정밀도: {round(precision, 4)}, 재현율: {round(recall, 4)}, F1: {round(f1, 4)}, AUC: {round(roc_auc, 4)}")

    return accuracy, precision, recall, f1, round(roc_auc, 4)


# 위스콘신 유방암 예측
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from lightgbm import plot_importance
from lightgbm import LGBMClassifier, early_stopping, log_evaluation
import matplotlib.pyplot as plt

datasets = load_breast_cancer()

cancer_df = pd.DataFrame(data=datasets.data, columns=datasets.feature_names)
cancer_df['target'] = datasets.target
X_features = cancer_df.iloc[:, :-1]
y_label = cancer_df.iloc[:, -1]

# 전체 데이터 중 80%는 학습용 데이터, 20%는 테스트용 데이터 추출
X_train, X_test, y_train, y_test = train_test_split(X_features, y_label, test_size=0.2, random_state=156)

# 위에서 만든 X_train, y_train을 다시 쪼개서 90%는 학습과 10% 검증용 데이터로 분리
X_tr, X_val, y_tr, y_val = train_test_split(X_train, y_train, test_size=0.1, random_state=156)

# 앞서 XGBoost와 동일하게 n_estimators는 400 설정
lgbm = LGBMClassifier(n_estimators=400, learning_rate=0.05)

# LightGBM도 XGBoost와 동일하게 조기 중단 수행 가능
evals = [(X_tr, y_tr), (X_val, y_val)]
lgbm.fit(X_tr, y_tr, eval_set=evals, eval_metric='logloss',
         callbacks=[early_stopping(stopping_rounds=50),
                    log_evaluation(period=1)])

pred = lgbm.predict(X_test)
pred_proba = lgbm.predict_proba(X_test)[:, 1]
evaluate_model(y_test, pred, pred_proba)

fig, ax = plt.subplots(figsize=(10, 12))
plot_importance(lgbm, ax=ax)
plt.tight_layout()
plt.show()

