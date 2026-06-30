import matplotlib.pyplot as plt
import seaborn as sns
from numpy import random
'''
sns.displot([1,2,2,2,3,4,5,5], kind='kde')
plt.show()

sns.displot([1,2,3,4,5], kind='kde')
plt.show()

'''

x = random.normal(loc=1,scale=2,size=(2,3))
print(x)

sns.displot(random.normal(size=100),kind = 'kde')
plt.show()

