import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix

# 1. 가상 데이터 정의
# 실제 정답 (0: 정상 메일, 1: 스팸 메일)
y_true = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]

# 필터가 계산한 스팸일 확률(0.0 ~ 1.0)
# 앞의 5개(정상 메일)는 점수가 낮고, 뒤의 5개(스팸 메일)는 점수가 높음. (노이즈 추가)
predict_probs = [0.1, 0.2, 0.4, 0.6, 0.3, 0.5, 0.7, 0.8, 0.9, 0.95]

threshold_list = []
precision_list = []
recall_list = []

for t_int in range(1, 100):
    threshold = t_int / 100

    y_pred = []
    for prob in predict_probs: # [1단계] 임계값 기준으로 예측 결과 생성
        if prob >= threshold:
            y_pred.append(1)
        elif prob < threshold:
            y_pred.append(0)

    # 2단계 confusion_matrix() 함수 사용해서 오차행렬 추출
    cm = confusion_matrix(y_true, y_pred, labels=[0, 1])

    # 행렬에서 각각의 요소 추출
    tn = cm[0, 0]
    fp = cm[0, 1]
    fn = cm[1, 0]
    tp = cm[1, 1]

    # 3단계 추출된 오차 행렬 값으로 정밀도와 재현율 계산
    if fp + tp == 0:
        precision = 1.0
    else:
        precision = tp / (fp + tp)

    if fn + tp == 0:
        recall = 0.0
    else:
        recall = tp / (fn + tp)
        threshold_list.append(threshold)
        precision_list.append(precision)
        recall_list.append(recall)
        if threshold in [0.3,	0.5,	0.6,		0.8]:
            print(f'Threshold:	{threshold:.3f},	Precision:	{precision:.3f},	Recall:	{recall:.3f} ->	')
            print(f'진짜 스팸 적발(TP):	{tp},	정상 메일을 스팸으로 오인(FP):	{fp}')
#	3.	Matplotlib를 이용한 트레이드오프 그래프 그리기
#	----------------------------------------------------
plt.figure(figsize=(10,	6))
#	정밀도(Precision)	선 설정 (붉은색 점선)
plt.plot(threshold_list,	precision_list,	linestyle='--',	color='red',	label='Precision')
#	재현율(Recall)	선 설정 (푸른색 실선)
plt.plot(threshold_list,	recall_list,	linestyle='-',	color='blue',	label='Recall')
plt.title('Precision	and	Recall Trade-off',	fontsize=15,	fontweight='bold')
plt.xlabel('Threshold',	fontsize=12)
plt.ylabel('Score',	fontsize=12)
plt.xticks([i /	10	for i in range(11)])
plt.grid(True,	linestyle=':',	alpha=0.6)
plt.legend(fontsize=12,	loc='center right')
plt.show()
