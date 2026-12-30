from qiskit.circuit.library import zz_feature_map
import matplotlib.pyplot as plt

feature_map = zz_feature_map(feature_dimension=2)
feature_map.draw('mpl')
plt.show()