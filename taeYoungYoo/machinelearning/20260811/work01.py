from sklearn.datasets import load_breast_cancer
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_score
import pandas as pd
import numpy as np

print('''------------------------------------------------------------
문제 1.1: Stratified K-Fold와 cross_val_score() 연동 교차 검증
------------------------------------------------------------''')

print('[1단계] 데이터 로드 및 모델 생성')
print('-> 유방암 데이터 로드 및 DecisionTreeClassifier 생성 완료.')


# 데이터 로드
cancer_df = load_breast_cancer()

# print(cancer_df.data) # X_data
# print(cancer_df.target_names) # Y name
# print(cancer_df.feature_names) # X_name
# print(cancer_df.target) # y_data

# 데이터 불러오기
cancer = pd.DataFrame(data=cancer_df, columns=cancer_df.feature_names)
cancer[cancer_df.feature_names] = cancer_df.data
cancer['label'] = cancer_df.target
# 데이터 전처리 완료
# print(cancer.info())
print(f'(전체 데이터 개수: {len(cancer)}개)')
print()
# 모델 객체 생성
dt_cls = DecisionTreeClassifier(random_state=156)

# Stratified K-Fold객체 생성
skfold = StratifiedKFold(n_splits=3)
print(f"[2단계] StratifiedKFold 분할기 설정 (n_splits={skfold.n_splits})")
print()
# cross_val_score 함수 사용
print('[3단계] cross_val_score() 수행')
print()
scores = cross_val_score(dt_cls, cancer[cancer_df.feature_names], cancer['label'], scoring='accuracy', cv=skfold.n_splits)

print('[4단계] 교차 검증 결과 출력')
print(f"- 교차 검증별 정확도 배열:{scores}") # 3번의 교차검증 정확도 출력
print(f"- 평균 검증 정확도: {np.mean(scores)}") # 평균 출력


