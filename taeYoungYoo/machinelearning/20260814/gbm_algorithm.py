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



# 이거 함수 한번 까보자
def get_new_feature_name_df(old_feature_name_df):
    # groupby('column_name').cumcount(): 그룹별로 순차 카운트
    feature_dup_df = pd.DataFrame(data=old_feature_name_df.groupby('column_name').cumcount(),
                                columns=['dup_cnt'])
    feature_dup_df = feature_dup_df.reset_index()
    new_feature_name_df = pd.merge(old_feature_name_df.reset_index(), feature_dup_df, how='outer')
    # 단순 숫자 인덱스# x[0] -> x['column_name'], x[1] -> x['dup_cnt'] 로 수정
    new_feature_name_df['column_name'] = new_feature_name_df[['column_name', 'dup_cnt']].apply(
                                lambda x : x['column_name'] + '_' + str(x['dup_cnt'])
                                if x['dup_cnt'] > 0 else x['column_name'], axis=1)

    new_feature_name_df = new_feature_name_df.drop(['index'], axis=1)
    return new_feature_name_df


# def get_human_dataset()
def get_human_dataset():
    feature_name_df = pd.read_csv('../20260813/human_activity/features.txt', sep=r'\s+',
                                  header=None, names=['column_index', 'column_name'])

    # 중복된 피처명을 수정
    new_feature_name_df = get_new_feature_name_df(feature_name_df)

    # DataFrame에 피처명을 컬럼으로 부여하기위해 리스트 객체로 다시 변환
    feature_name = new_feature_name_df.iloc[:, 1].values.tolist()

    # 학습 피처 데이터 셋과 테스트 피처 데이터를 DataFrame으로 로딩, 컬럼은 feature_name 적용
    X_train = pd.read_csv('../20260813/human_activity/train/X_train.txt', sep=r'\s+', names=feature_name)
    X_test = pd.read_csv('../20260813/human_activity/test/X_test.txt', sep=r'\s+', names=feature_name)

    # 학습 레이블(정답)과 테스트 레이블(정답) 데이터를 DataFrame으로 로딩하고 컬럼명은 action으로 부여
    y_train = pd.read_csv('../20260813/human_activity/train/y_train.txt', sep=r'\s+', header=None, names=['action'])
    y_test = pd.read_csv('../20260813/human_activity/test/y_test.txt', sep=r'\s+', header=None, names=['action'])

    # 로드 된 학습/테스트용 DataFrame을 모두 반환
    return X_train, X_test, y_train, y_test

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


X_train, X_test, y_train, y_test = get_human_dataset()

# GBM 수행시간 측정: 시작시간 설정
start_time = time.time()

gb_clf = GradientBoostingClassifier(random_state=0)
gb_clf.fit(X_train, y_train)
gb_pred = gb_clf.predict(X_test)
gb_accuracy = accuracy_score(y_test, gb_pred)
print(f"GBM 정확도: {gb_accuracy:.4f}")

end_time = time.time()
print(f"GBM  수행시간: {end_time - start_time:.1f} 초")


dataset = load_breast_cancer()
X_features = dataset.data
y_label = dataset.target

cancer_df = pd.DataFrame(data=X_features, columns=dataset.feature_names)
cancer_df['target'] = y_label
cancer_df.head(3)

X_features = cancer_df.iloc[:, :-1]
y_label = cancer_df.iloc[:, -1]

# 전체 데이터 중 80%는 학습용 데이터, 20%는 테스트용 데이터 추출
X_train, X_test, y_train, y_test = train_test_split(X_features, y_label, test_size=0.2, random_state=156)


# XGBClassifier 객체 생성
xgb = XGBClassifier(n_estimators=400, learning_rate=0.1, max_depth=3,
                    early_stopping_rounds= 50, eval_metric='logloss')

evals = [(X_test), (y_test)]
xgb.fit(X_train, y_train, eval_set=evals, verbose=True)

preds = xgb.predict(X_test)
pred_proba = xgb.predict_proba(X_test)[:, 1]

evaluate_model(y_test, preds, pred_proba)

fig, ax = plt.subplots(figsize=(10, 12))
plot_importance(xgb, ax=ax)
plt.tight_layout()
plt.show()
