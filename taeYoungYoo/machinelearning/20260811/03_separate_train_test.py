from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

iris = load_iris()
dt_clf = DecisionTreeClassifier(random_state=42)
train_data = iris.data
train_label = iris.target
dt_clf.fit(train_data, train_label)

# 학습 데이터 셋으로 예측 수행
pred = dt_clf.predict(train_data)
print('예측 정확도:', accuracy_score(train_label, pred)) # overfitting(과적합 발생) 학습된 데이터를 예측하게하면 예측 잘함

# 학습/테스트 데이터 세트 분리
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split


dt_clf = DecisionTreeClassifier() # 모델 객체 생성하고
iris_data = load_iris() # 데이터 불러오고

# 모델에 집어넣을 학습데이터와 검증데이터를 나눠주고
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris_data.target,
                                                    test_size=0.3, random_state=121)

# 모델에 데이터를 적합시켜서 학습시켜주고
dt_clf.fit(X_train, y_train)

# 학습된 모델을 이용해서 예측해보고
pred = dt_clf.predict(X_test)

# 예측이 잘맞는지 정확도 얼마나 나오는지 확인
print('예측 정확도: {0:.4f}'.format(accuracy_score(y_test, pred)))

# overfitting 지금 데이터가 총 150개 있고 0번인덱스 부터 99번인덱스까지는 setosa, virginica만 있음. 근데 여기서 120개의 데이터(80%)만 추출해서 모델을 만들고
# 나머지 30개 versicolor를 예측하라고하면 성능이 잘 안나옴. 이슈발생 이런문제를 해결하기위해 train, test를 다양하게 만들어가며 
# 돌려서 일반화(generalization) 성능을 올리려는 기술이 등장함
# 




