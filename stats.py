import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


random_100 = np.random.normal(loc = 3, scale = 1, size = 100)
random_10000 = np.random.normal(loc = 3, scale = 1, size = 10000)

stats_100 = pd.Series(random_100).describe()
stats_100["skew"] = pd.Series(random_100).skew()
stats_100["variance"] = pd.Series(random_100).var()
stats_100["standard deviation"] = pd.Series(random_100).std()
stats_100["range"] = max(random_100) - min(random_100)

stats_10000 = pd.Series(random_10000).describe()
stats_10000["skew"] = pd.Series(random_10000).skew()
stats_10000["variance"] = pd.Series(random_10000).var()
stats_10000["standard deviation"] = pd.Series(random_10000).std()
stats_10000["range"] = max(random_10000) - min(random_10000)

comparison = pd.DataFrame({"n = 100": stats_100, "n = 10 000": stats_10000})

print(comparison)

plt.figure(figsize=(14,5))

plt.subplot(1,2,1)
plt.hist(random_100, bins=30, edgecolor="black")
plt.title("Histogram dla 100")

plt.subplot(1,2,2)
plt.hist(random_10000, bins=30, edgecolor="black")
plt.title("Histogram dla 10 000")

plt.tight_layout()
plt.show()

print("Im więcej wartości, tym bardziej wygląda na rozkłąd normalny")
