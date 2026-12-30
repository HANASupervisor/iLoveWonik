from sklearn.datasets import fetch_openml
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split
from lightgbm import LGBMClassifier, early_stopping
from sklearn.metrics import accuracy_score

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# step1 데이터 로드 및 탐색
print('---[Step 1] 데이터 로딩')
titanic = fetch_openml('titanic', version=1, as_frame=True, parser='auto')
df = titanic.frame
print(df.head())
print(df.info())
# print(type(df)) # <class 'pandas.DataFrame'>

# step2 데이터 전처리(결측치 및 문자열 처리)
# 아래의 컬럼을 제거
drop_cols = ['name', 'ticket', 'cabin', 'boat', 'body', 'home.dest']
df = df.drop(drop_cols, axis=1)
print(df.info())

# age, fare의 결측치 값을 median 값으로 채워라
df['age'] = df['age'].fillna(df['age'].median())
df['fare'] = df['fare'].fillna(df['fare'].median())
# print(df['embarked'].value_counts())
# print(type(df['embarked'].value_counts()))
df['embarked'] = df['embarked'].fillna(df['embarked'].value_counts().idxmax())
# print(df['embarked'].value_counts())

# print(df.loc[:,['pclass', 'sex', 'embarked']].value_counts())

# 문자로 되어있는 '객실 등급', '성별', '탑승 항구'를 
# pd.get_dummies()를 이용해 숫자로 변환
df['pclass'] = df['pclass'].astype(str)
label = pd.get_dummies(df.loc[:, ['pclass', 'sex', 'embarked']])

# 원핫인코딩 안된 데이터 지움
df = df.drop(['pclass', 'sex', 'embarked'], axis=1)

# 데이터 프레임 합치기
df = pd.concat([df, label], axis=1)

# 정답컬럼 survived는 문자열0, 1을 숫자로 변경후 분리
df['survived'] = list(map(int, df['survived']))


# step3 데이터 분할
X_train, X_test, y_train, y_test = train_test_split(df.iloc[:,1:], df.iloc[:,0], shuffle=True, test_size=0.2, random_state=42)

# step4 lightgbm모델 학습
light_gbm = LGBMClassifier(n_estimators=400)
evals = [(X_train, y_train), (X_test, y_test)]
light_gbm.fit(X_train, y_train, eval_set=evals, 
              callbacks=[early_stopping(stopping_rounds=50)])


# step5 성능 평가 및 변수 중요도 시각화
y_pred = light_gbm.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f'최종 예측 정확도: {accuracy}')
from lightgbm import plot_importance
fig, ax = plt.subplots(figsize=(10, 12))
plot_importance(light_gbm, ax=ax, max_num_features=5, title='LightGBM Feature Importance (Top 5 - Titanic)')
plt.show()