# 모델링의 목적은 좋은 성능을 가진 모델을 만들어내는 것이다. 그렇다면 좋은 모델을 어떻게 하면 만들어낼수 있을까?
# 하이퍼파라미터를 계속 튜닝해서 성능이 높은 좋은 모델을 선택한다면 될것이다 머신러닝에서도 비슷한 개념이 존재한다. 바로 gridsearch이다
# 전부 확인해보고 가장 우수한 조합을 선택하고 자동으로 하이퍼파라미터 튜닝을 진행해주는 함수이다. 지금부터 이걸 이용해본다. 
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import GridSearchCV, train_test_split

# 데이터를 로딩하고 
iris_data = load_iris()
# 학습 데이터와 테스트 데이터 분리
X_train, X_test, y_train, y_test = train_test_split(iris_data.data, iris_data.target,
                                                    test_size=0.2, random_state=42)

# Decision tree 모델 객체 생성
dtree = DecisionTreeClassifier(random_state=42)

## parameter 들을 dictionary 형태로 설정
parameters = {'max_depth': [1, 2, 3],
              'min_samples_split': [2, 3]}

# param_grid의 하이퍼파라미터들을 3개의 train, test set fold로 나누어서 테스트 수행 설정.
grid_dtree = GridSearchCV(dtree, param_grid=parameters, cv=3, refit=True)

# 붓꽃 Train데이터로 param_grid의 하이퍼파라미터들을 순차적으로 학습/평가
grid_dtree.fit(X_train, y_train)

# GridSearchCV 결과 추출하여  DataFrame으로 변환
scores_df = pd.DataFrame(grid_dtree.cv_results_)
scores_df[['params', 'mean_test_score', 'rank_test_score', 'split0_test_score', 'split1_test_score', 'split2_test_score']]


# GridSearchCV 객체 속성
print(f'GridSearchCV 최적 파라미터: {grid_dtree.best_params_}') # best_params_ 이런식으로 내부에서 동작하는 경우 _가 들어감.
print(f'GridSearchCV 최고 정확도: {grid_dtree.best_score_:.4f}')

# GridSearchCV의 refit으로 이미 학습이 된 estimator 변환
estimator = grid_dtree.best_estimator_

# GridSearchCV의 best_estimator_는 이미 최적 하이퍼파라미터로 학습이 됨.
pred = estimator.predict(X_test)
print(f'테스트 데이터 세트 정확도: {accuracy_score(y_test, pred):.4f}')


