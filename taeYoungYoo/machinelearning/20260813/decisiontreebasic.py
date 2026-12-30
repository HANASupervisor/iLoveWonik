# decision tree 강점
# 도출 과정이 시각적으로 명확하고 설명가능
# 단점: 과적합이 쉽게 발생함.

# 불순도: 하나의 노드에 서로다른 카테고리 데이터들이 얼마나 무작위로 섞여있는지 나타내는 척도
# 트리학습: 노드를 더 순수하게 만드는 과정
# 지니 계수: 결정 트리의 기본 값

#  자식노드로 분할할때 불순도가 가장 크게 감소하는 방향으로 분할을 수행
from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier(
    max_depth=5, # 깊이 제한
    min_samples_split=10, # 분할 최소 샘플 수
    min_samples_leaf=5, # 잎부분에 최소 샘플 수
    max_features='sqrt', # 피처 사용 제한
    random_state=42 # 재현성
)


# 붓꽃 데이터 세트를 DecisionTreeClassifier로 학습
from sklearn.tree import DecisionTreeClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import export_graphviz
import graphviz

# DecisionTree Classifier 생성
dt_clf = DecisionTreeClassifier(random_state=156)

# 붓꽃 데이터를 로딩하고, 학습과 테스트 데이터 셋으로 분리
iris_data = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris_data.data, iris_data.target, 
                                                    test_size=0.2, random_state=11)

# DecisionTreeClassifier 학습
dt_clf.fit(X_train, y_train)


# # 기본 모델 설정
# dt_base = DecisionTreeClassifier(random_state=156)
# dt_base.fit(X_train, y_train)

# # min_samples_leaf 설정 (과적합 완화)
# dt_msl = DecisionTreeClassifier(random_state=156, max_depth=3)
# dt_msl.fit(X_train, y_train)

# # 깊이와 샘플 수 병렬
# dt_balance = DecisionTreeClassifier(
#     random_state=156,
#     min_samples_split=4
# )

# dt_balance.fit(X_train, y_train)

# export_graphviz()의 호출: out_file로 지정된 tree.dot 파일을 생성함.
# impurity: 각 노드에 불순도 수치 표시 여부
export_graphviz(dt_clf, out_file='tree.dot', class_names=iris_data.target_names,
                feature_names=iris_data.feature_names, impurity=True, filled=True)

# 위에서 생성된 tree.dot파일을 Graphviz로 읽고 시각화
with open("tree.dot") as f:
    dot_graph = f.read()

src = graphviz.Source(dot_graph)
src.view(filename='tree_minsamplesplit_2')




