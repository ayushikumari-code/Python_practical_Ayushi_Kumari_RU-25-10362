# Name: Ayshi Kumari
# ERP: RU-25-10362
# Unit: 4
# Question: 4.3 - NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(7)
stores = ["Store A", "Store B", "Store C", "Store D"]


flat = np.random.randint(1000, 5000, size=120).astype(float)
flat[[5, 47, 99]] = -1  
data = flat.reshape(30, 4)
weekly = flat[:120].reshape(3, 10, 4)  
print("1D shape:", flat.shape, "| Matrix shape:", data.shape, "| Weekly view shape:", weekly.shape)


masked = np.ma.masked_less(data, 0)
medians = np.ma.median(masked, axis=0).filled()
clean = np.where(data < 0, medians, data)
print("\nInvalid values replaced with column medians:", np.round(medians, 1))

print("\n--- Column-wise (per store) statistics ---")
for i, s in enumerate(stores):
    col = clean[:, i]
    print(f"{s}: sum={col.sum():.0f}, mean={col.mean():.1f}, std={col.std():.1f}, best day={col.argmax() + 1}")

print("\n--- Row-wise (per day) statistics (first 5 days) ---")
print("Daily totals:", clean.sum(axis=1)[:5])
print("Daily means :", np.round(clean.mean(axis=1)[:5], 1))
print("Best store per day:", [stores[i] for i in clean.argmax(axis=1)[:5]])

print("\n--- Slicing ---")
print("Days 1-7 for Store B:", clean[0:7, 1])
print("Block 2 (days 11-20) mean per store:", np.round(clean[10:20].mean(axis=0), 1))
print("Last 3 days, stores C & D:\n", clean[-3:, 2:])

threshold = np.percentile(clean, 90)
outliers = clean[clean > threshold]
print(f"\n90th percentile = {threshold:.1f}; outliers above it ({outliers.size}): {np.sort(outliers)}")


share = clean / clean.sum(axis=1, keepdims=True) * 100  
print("\nPercentage share of each store (first 3 days):\n", np.round(share[:3], 2))
with_gst = clean * 1.18  
print("\nDay-1 sales with 18% GST:", np.round(with_gst[0], 2))
normalized = (clean - clean.mean(axis=0)) / clean.std(axis=0) 
print("Normalized (z-score) first 3 days:\n", np.round(normalized[:3], 3))


'''OUTPUT

1D shape: (120,) | Matrix shape: (30, 4) | Weekly view shape: (3, 10, 4)

Invalid values replaced with column medians: [2509.  2607.  3023.5 2940.5]

--- Column-wise (per store) statistics ---
Store A: sum=85003, mean=2833.4, std=1098.5, best day=29
Store B: sum=83563, mean=2785.4, std=1071.7, best day=9
Store C: sum=91532, mean=3051.1, std=1208.8, best day=21
Store D: sum=89791, mean=2993.0, std=1123.7, best day=9

--- Row-wise (per day) statistics (first 5 days) ---
Daily totals: [ 8482.  9768. 14682. 10969. 12943.]
Daily means : [2120.5 2442.  3670.5 2742.2 3235.8]
Best store per day: ['Store D', 'Store D', 'Store C', 'Store A', 'Store C']

--- Slicing ---
Days 1-7 for Store B: [2220. 2607. 4257. 1345. 1904. 2456. 4584.]
Block 2 (days 11-20) mean per store: [2520.1 2947.1 3246.9 2947.4]
Last 3 days, stores C & D:
 [[1349. 3155.]
 [1844. 2859.]
 [1636. 1276.]]

90th percentile = 4584.4; outliers above it (12): [4588. 4594. 4651. 4656. 4769. 4775. 4817. 4859. 4896. 4923. 4927. 4963.]

Percentage share of each store (first 3 days):
 [[13.85 26.17 18.12 41.85]
 [26.65 26.69 19.65 27.02]
 [16.16 28.99 30.45 24.4 ]]

Day-1 sales with 18% GST: [1386.5  2619.6  1813.66 4189.  ]
Normalized (z-score) first 3 days:
 [[-1.51  -0.528 -1.253  0.496]
 [-0.21  -0.166 -0.937 -0.315]
 [-0.42   1.373  1.174  0.525]]
'''