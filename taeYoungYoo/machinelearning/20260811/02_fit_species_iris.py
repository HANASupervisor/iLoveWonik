from sklearn.datasets import load_iris # 데이터 로드
from sklearn.tree import DecisionTreeClassifier # decisiontree 분류모델(회귀모델도 있음)
from sklearn.model_selection import train_test_split # train, test를 분리시키기위해 사용하는 모듈

import pandas as pd

# iris 데이터 로드
iris = load_iris()

keys = load_iris()
print(f'붓꽃 데이터 세트의 key: {keys}')

# iris.data: Iris 데이터 세트에서 피처(feature)마능로 된 데이터(numpy 형태)

# iris.target: 붗꽃 데이터 세트에서 레이블(정답) 데이터(numpy 형태)
iris_data = iris.data

# iris.target: 붓꽃 데이터 세트에서 레이블(정답) 데이터 (numpy 형태)
iris_label = iris.target
print('iris target값:', iris_label)
print('iris target명:', iris.target_names)

# 붓꽃 데이터 세트를 dataframe으로 변환
iris_df = pd.DataFrame(data=iris_data, columns=iris.feature_names)
iris_df['label'] = iris.target
print(f'데이터 행의 개수: {len(iris_df)}')
print(iris_df.head(3))

# 학습 데이터와 테스트 데이터(검증용) 분리
# 학습데이터 = 80%, 테스트 데이터: 20%
# 아래코드 설명 => iris 데이터 쓸거고 iris_label(virginica, versicolor, setosa) 이걸 예측할거고
# shuffle 데이터를 무작위로 섞을거고, test_dataset은 0.2로 할거고 seed번호는 42로 할거임
X_train, X_test, y_train, y_test = train_test_split(iris_data, iris_label, shuffle=True,
                                                    test_size=0.2, random_state=42) 


# DecisionTreeClassifier라고 의사결정나무 써서 분류 진행할거임
dt_clf = DecisionTreeClassifier(random_state=42) # DecisiionTree 분류모델 객체 생성(class 호출한다고 생각하셈)
dt_clf.fit(X_train, y_train) # 학습 수행

# 학습이 완료된 DecisionTreeClassifier 객체에서 테스트 데이터 세트로 예측 수행
pred = dt_clf.predict(X_test)

# 정확도 측정: accuracy_score 실제 정답을 몇개나 맞췄는지 비율로 볼수 있음
from sklearn.metrics import accuracy_score
print('예측 정확도:', accuracy_score(y_test, pred))

# 학습 데이터와 테스트 데이터를 분리하는 이유 학습데이터로 테스트를 돌리면 맞추니까 하지만 우리가 원하는건 미래에 들어올 데이터를 정확하게 예측해야하니 
# 학습된 데이터와는 별개의 데이터를 이용해서 예측을 진행해야한다. 
