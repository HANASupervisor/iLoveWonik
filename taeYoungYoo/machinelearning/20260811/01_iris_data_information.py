# iris 데이터 로드
from sklearn.datasets import load_iris

# 
iris = load_iris()
print(type(iris)) # <class 'sklearn.utils._bunch.Bunch'>
# iris 데이터의 타입 데이터만 들어있는게 아니라 여러 설명들이 같이 있음. 여기서 데이터만 추출해서 확인해야함

# Bunch 클래스안에 data를 추출해서 로드해서 이용할거임
keys = iris.keys()
print('iris keys:', keys) # iris keys: dict_keys(['data', 'target', 'frame', 'target_names', 'DESCR', 'feature_names', 'filename', 'data_module'])

# sepal length 꽃받침 길이, sepal width 꽃받침 너비, petal length 꽃잎 길이 petal width 꽃잎 너비
# 위 4가지 변수를 이용해서 붓꽃의 종류를 예측하는 모델을 만들거임 (지도학습 중 분류모델 만들것)
print("\n feature_names의 type:", type(iris.feature_names)) # ['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']
print(iris.feature_names)

print('\n target_names의 type:', type(iris.target_names)) # ['setosa' 'versicolor' 'virginica']
print(iris.target_names)

print('\n data의 type:', type(iris.data))
print(' data의 shape:', iris.data.shape)
print(iris['data'])

print('\n target의 type:', type(iris.target))
print('  target의 shape:', iris.target.shape)
print(iris.target)
