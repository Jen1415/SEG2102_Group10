### Decision table: fastest index per query

| size | query | best_config | best_median_ms | speedup_vs_none | index_mb | insert_overhead_pct |
|---|---|---|---|---|---|---|
| 100k | Q1_user_eq | single | 0.528 | 50.3 | 0.6 | 46.2 |
| 100k | Q2_cat_status_price | compound | 0.593 | 47.6 | 1.8 | 52.8 |
| 100k | Q3_text | text | 1.755 | n/a | 16.9 | 679.5 |
| 100k | Q4_user_range | single | 1.082 | 30.4 | 0.6 | 46.2 |
| 100k | Q5_active_price | partial | 0.657 | 42.2 | 0.2 | 3.8 |
| 1m | Q1_user_eq | single | 0.559 | 447.5 | 6.8 | 45.3 |
| 1m | Q2_cat_status_price | compound | 1.493 | 185.2 | 17.6 | 74.1 |
| 1m | Q3_text | text | 13.227 | n/a | 127.3 | 3134.2 |
| 1m | Q4_user_range | single | 1.022 | 303.2 | 6.8 | 45.3 |
| 1m | Q5_active_price | partial | 2.924 | 94.7 | 1.5 | 14.6 |
| 5m | Q1_user_eq | single | 0.572 | 2307.8 | 34.5 | 97.1 |
| 5m | Q2_cat_status_price | compound | 4.145 | 337.9 | 88.5 | 143.8 |
| 5m | Q3_text | text | 52.812 | n/a | 528.7 | 8731.2 |
| 5m | Q4_user_range | single | 1.305 | 1239.0 | 34.5 | 97.1 |
| 5m | Q5_active_price | partial | 11.679 | 122.1 | 5.3 | 5.2 |

### Read latency summary (ms)

| size | config | query | median_ms | std_ms | mean_ms | p95_ms | n | qps |
|---|---|---|---|---|---|---|---|---|
| 100k | compound | Q1_user_eq | 26.884 | 0.296 | 26.954 | 28.583 | 25 | 37.101 |
| 100k | compound | Q2_cat_status_price | 0.593 | 0.03 | 0.585 | 0.744 | 150 | 1710.162 |
| 100k | compound | Q4_user_range | 33.897 | 1.029 | 33.273 | 36.759 | 25 | 30.055 |
| 100k | compound | Q5_active_price | 28.425 | 0.405 | 28.521 | 29.959 | 25 | 35.062 |
| 100k | hashed | Q1_user_eq | 0.593 | 0.034 | 0.612 | 0.815 | 150 | 1634.61 |
| 100k | hashed | Q2_cat_status_price | 27.346 | 1.189 | 28.452 | 31.661 | 25 | 35.147 |
| 100k | hashed | Q4_user_range | 32.956 | 1.883 | 33.026 | 36.686 | 25 | 30.279 |
| 100k | hashed | Q5_active_price | 28.117 | 0.457 | 28.291 | 30.132 | 25 | 35.347 |
| 100k | none | Q1_user_eq | 26.557 | 1.462 | 27.861 | 32.55 | 25 | 35.892 |
| 100k | none | Q2_cat_status_price | 28.231 | 0.882 | 28.725 | 31.239 | 25 | 34.813 |
| 100k | none | Q4_user_range | 32.935 | 1.682 | 33.536 | 39.349 | 25 | 29.819 |
| 100k | none | Q5_active_price | 27.709 | 0.3 | 28.113 | 30.482 | 25 | 35.571 |
| 100k | partial | Q1_user_eq | 26.591 | 0.407 | 26.917 | 28.798 | 25 | 37.152 |
| 100k | partial | Q2_cat_status_price | 27.246 | 0.712 | 27.843 | 31.771 | 25 | 35.915 |
| 100k | partial | Q4_user_range | 33.465 | 2.093 | 33.569 | 38.001 | 25 | 29.789 |
| 100k | partial | Q5_active_price | 0.657 | 0.042 | 0.682 | 0.872 | 150 | 1467.165 |
| 100k | single | Q1_user_eq | 0.528 | 0.031 | 0.531 | 0.641 | 150 | 1883.925 |
| 100k | single | Q2_cat_status_price | 27.624 | 0.653 | 28.125 | 31.283 | 25 | 35.555 |
| 100k | single | Q4_user_range | 1.082 | 0.147 | 1.023 | 1.545 | 150 | 977.708 |
| 100k | single | Q5_active_price | 28.423 | 0.758 | 28.497 | 32.4 | 25 | 35.091 |
| 100k | text | Q1_user_eq | 26.68 | 0.584 | 26.953 | 30.375 | 25 | 37.102 |
| 100k | text | Q2_cat_status_price | 27.514 | 1.063 | 28.134 | 32.144 | 25 | 35.544 |
| 100k | text | Q3_text | 1.755 | 0.077 | 1.807 | 2.259 | 150 | 553.459 |
| 100k | text | Q4_user_range | 32.922 | 1.596 | 33.064 | 37.742 | 25 | 30.245 |
| 100k | text | Q5_active_price | 31.016 | 1.821 | 30.745 | 34.276 | 25 | 32.525 |
| 1m | compound | Q1_user_eq | 247.832 | 1.929 | 246.561 | 255.04 | 25 | 4.056 |
| 1m | compound | Q2_cat_status_price | 1.493 | 0.109 | 1.558 | 1.919 | 150 | 641.769 |
| 1m | compound | Q4_user_range | 305.735 | 14.772 | 304.563 | 337.543 | 25 | 3.283 |
| 1m | compound | Q5_active_price | 278.874 | 3.915 | 279.298 | 289.558 | 25 | 3.58 |
| 1m | hashed | Q1_user_eq | 0.599 | 0.031 | 0.606 | 0.757 | 150 | 1650.71 |
| 1m | hashed | Q2_cat_status_price | 274.886 | 6.393 | 277.568 | 291.757 | 25 | 3.603 |
| 1m | hashed | Q4_user_range | 299.577 | 15.319 | 305.487 | 338.923 | 25 | 3.273 |
| 1m | hashed | Q5_active_price | 281.855 | 2.138 | 281.846 | 300.587 | 25 | 3.548 |
| 1m | none | Q1_user_eq | 250.177 | 4.415 | 252.974 | 267.24 | 25 | 3.953 |
| 1m | none | Q2_cat_status_price | 276.452 | 1.824 | 277.259 | 285.439 | 25 | 3.607 |
| 1m | none | Q4_user_range | 309.916 | 14.903 | 312.215 | 347.426 | 25 | 3.203 |
| 1m | none | Q5_active_price | 276.84 | 3.412 | 276.318 | 283.327 | 25 | 3.619 |
| 1m | partial | Q1_user_eq | 245.996 | 0.81 | 246.554 | 251.953 | 25 | 4.056 |
| 1m | partial | Q2_cat_status_price | 274.994 | 2.634 | 275.171 | 286.14 | 25 | 3.634 |
| 1m | partial | Q4_user_range | 324.806 | 24.86 | 323.182 | 375.708 | 25 | 3.094 |
| 1m | partial | Q5_active_price | 2.924 | 0.07 | 2.991 | 3.766 | 150 | 334.282 |
| 1m | single | Q1_user_eq | 0.559 | 0.019 | 0.572 | 0.692 | 150 | 1746.888 |
| 1m | single | Q2_cat_status_price | 276.742 | 3.285 | 276.169 | 282.737 | 25 | 3.621 |
| 1m | single | Q4_user_range | 1.022 | 0.137 | 1.11 | 1.643 | 150 | 900.89 |
| 1m | single | Q5_active_price | 279.611 | 6.455 | 283.199 | 300.197 | 25 | 3.531 |
| 1m | text | Q1_user_eq | 248.09 | 4.033 | 249.335 | 258.518 | 25 | 4.011 |
| 1m | text | Q2_cat_status_price | 274.474 | 5.398 | 278.317 | 295.696 | 25 | 3.593 |
| 1m | text | Q3_text | 13.227 | 0.265 | 13.166 | 17.012 | 150 | 75.952 |
| 1m | text | Q4_user_range | 301.659 | 15.988 | 302.194 | 336.659 | 25 | 3.309 |
| 1m | text | Q5_active_price | 273.869 | 8.729 | 278.682 | 304.438 | 25 | 3.588 |
| 5m | compound | Q1_user_eq | 1218.034 | 47.029 | 1245.489 | 1353.019 | 25 | 0.803 |
| 5m | compound | Q2_cat_status_price | 4.145 | 0.187 | 4.367 | 5.897 | 150 | 228.987 |
| 5m | compound | Q4_user_range | 1561.621 | 98.069 | 1523.785 | 1721.156 | 25 | 0.656 |
| 5m | compound | Q5_active_price | 1400.448 | 74.852 | 1421.129 | 1574.559 | 25 | 0.704 |
| 5m | hashed | Q1_user_eq | 0.595 | 0.024 | 0.61 | 0.755 | 150 | 1639.129 |
| 5m | hashed | Q2_cat_status_price | 1336.147 | 17.971 | 1351.091 | 1391.795 | 25 | 0.74 |
| 5m | hashed | Q4_user_range | 1528.993 | 99.863 | 1482.204 | 1627.911 | 25 | 0.675 |
| 5m | hashed | Q5_active_price | 1340.455 | 12.976 | 1353.776 | 1458.373 | 25 | 0.739 |
| 5m | none | Q1_user_eq | 1320.086 | 83.417 | 1347.377 | 1531.743 | 25 | 0.742 |
| 5m | none | Q2_cat_status_price | 1400.429 | 70.335 | 1421.666 | 1568.884 | 25 | 0.703 |
| 5m | none | Q4_user_range | 1616.891 | 86.334 | 1621.611 | 1850.198 | 25 | 0.617 |
| 5m | none | Q5_active_price | 1426.588 | 56.168 | 1485.279 | 1662.933 | 25 | 0.673 |
| 5m | partial | Q1_user_eq | 1222.269 | 57.321 | 1243.95 | 1353.9 | 25 | 0.804 |
| 5m | partial | Q2_cat_status_price | 1373.976 | 35.943 | 1376.689 | 1459.159 | 25 | 0.726 |
| 5m | partial | Q4_user_range | 1504.482 | 97.878 | 1484.706 | 1657.723 | 25 | 0.674 |
| 5m | partial | Q5_active_price | 11.679 | 0.314 | 12.194 | 15.302 | 150 | 82.011 |
| 5m | single | Q1_user_eq | 0.572 | 0.026 | 0.591 | 0.732 | 150 | 1692.677 |
| 5m | single | Q2_cat_status_price | 1455.615 | 46.913 | 1468.628 | 1592.133 | 25 | 0.681 |
| 5m | single | Q4_user_range | 1.305 | 0.082 | 1.344 | 1.891 | 150 | 743.871 |
| 5m | single | Q5_active_price | 1521.482 | 49.096 | 1538.864 | 1646.239 | 25 | 0.65 |
| 5m | text | Q1_user_eq | 1232.767 | 24.975 | 1245.308 | 1314.311 | 25 | 0.803 |
| 5m | text | Q2_cat_status_price | 1516.874 | 75.97 | 1465.391 | 1581.326 | 25 | 0.682 |
| 5m | text | Q3_text | 52.812 | 0.826 | 53.56 | 61.542 | 150 | 18.671 |
| 5m | text | Q4_user_range | 1598.385 | 137.594 | 1558.137 | 1784.086 | 25 | 0.642 |
| 5m | text | Q5_active_price | 1347.875 | 22.874 | 1353.559 | 1411.017 | 25 | 0.739 |

### explain() summary

| size | config | query | plan | index_used | collscan | execution_ms | keys_examined | docs_examined | n_returned |
|---|---|---|---|---|---|---|---|---|---|
| 100k | none | Q1_user_eq | COLLSCAN | nan | True | 30 | 0 | 100000 | 11 |
| 100k | none | Q2_cat_status_price | COLLSCAN | nan | True | 29 | 0 | 100000 | 14 |
| 100k | none | Q4_user_range | COLLSCAN | nan | True | 34 | 0 | 100000 | 117 |
| 100k | none | Q5_active_price | COLLSCAN | nan | True | 28 | 0 | 100000 | 62 |
| 100k | single | Q1_user_eq | FETCH>IXSCAN | user_id_1 | False | 0 | 11 | 11 | 11 |
| 100k | single | Q2_cat_status_price | COLLSCAN | nan | True | 32 | 0 | 100000 | 14 |
| 100k | single | Q4_user_range | FETCH>IXSCAN | user_id_1 | False | 0 | 117 | 117 | 117 |
| 100k | single | Q5_active_price | COLLSCAN | nan | True | 28 | 0 | 100000 | 62 |
| 100k | compound | Q1_user_eq | COLLSCAN | nan | True | 30 | 0 | 100000 | 11 |
| 100k | compound | Q2_cat_status_price | FETCH>IXSCAN | category_1_status_1_price_1 | False | 0 | 14 | 14 | 14 |
| 100k | compound | Q4_user_range | COLLSCAN | nan | True | 33 | 0 | 100000 | 117 |
| 100k | compound | Q5_active_price | COLLSCAN | nan | True | 29 | 0 | 100000 | 62 |
| 100k | text | Q1_user_eq | COLLSCAN | nan | True | 32 | 0 | 100000 | 11 |
| 100k | text | Q2_cat_status_price | COLLSCAN | nan | True | 34 | 0 | 100000 | 14 |
| 100k | text | Q3_text | TEXT_MATCH>FETCH>IXSCAN | description_text | False | 1 | 224 | 224 | 224 |
| 100k | text | Q4_user_range | COLLSCAN | nan | True | 32 | 0 | 100000 | 117 |
| 100k | text | Q5_active_price | COLLSCAN | nan | True | 28 | 0 | 100000 | 62 |
| 100k | hashed | Q1_user_eq | FETCH>IXSCAN | user_id_hashed | False | 0 | 11 | 11 | 11 |
| 100k | hashed | Q2_cat_status_price | COLLSCAN | nan | True | 28 | 0 | 100000 | 14 |
| 100k | hashed | Q4_user_range | COLLSCAN | nan | True | 33 | 0 | 100000 | 117 |
| 100k | hashed | Q5_active_price | COLLSCAN | nan | True | 30 | 0 | 100000 | 62 |
| 100k | partial | Q1_user_eq | COLLSCAN | nan | True | 33 | 0 | 100000 | 11 |
| 100k | partial | Q2_cat_status_price | COLLSCAN | nan | True | 28 | 0 | 100000 | 14 |
| 100k | partial | Q4_user_range | COLLSCAN | nan | True | 31 | 0 | 100000 | 117 |
| 100k | partial | Q5_active_price | FETCH>IXSCAN | price_1 | False | 0 | 62 | 62 | 62 |
| 1m | none | Q1_user_eq | COLLSCAN | nan | True | 298 | 0 | 1000000 | 6 |
| 1m | none | Q2_cat_status_price | COLLSCAN | nan | True | 300 | 0 | 1000000 | 144 |
| 1m | none | Q4_user_range | COLLSCAN | nan | True | 305 | 0 | 1000000 | 70 |
| 1m | none | Q5_active_price | COLLSCAN | nan | True | 295 | 0 | 1000000 | 540 |
| 1m | single | Q1_user_eq | FETCH>IXSCAN | user_id_1 | False | 2 | 6 | 6 | 6 |
| 1m | single | Q2_cat_status_price | COLLSCAN | nan | True | 282 | 0 | 1000000 | 144 |
| 1m | single | Q4_user_range | FETCH>IXSCAN | user_id_1 | False | 0 | 70 | 70 | 70 |
| 1m | single | Q5_active_price | COLLSCAN | nan | True | 279 | 0 | 1000000 | 540 |
| 1m | compound | Q1_user_eq | COLLSCAN | nan | True | 264 | 0 | 1000000 | 6 |
| 1m | compound | Q2_cat_status_price | FETCH>IXSCAN | category_1_status_1_price_1 | False | 0 | 144 | 144 | 144 |
| 1m | compound | Q4_user_range | COLLSCAN | nan | True | 306 | 0 | 1000000 | 70 |
| 1m | compound | Q5_active_price | COLLSCAN | nan | True | 279 | 0 | 1000000 | 540 |
| 1m | text | Q1_user_eq | COLLSCAN | nan | True | 261 | 0 | 1000000 | 6 |
| 1m | text | Q2_cat_status_price | COLLSCAN | nan | True | 280 | 0 | 1000000 | 144 |
| 1m | text | Q3_text | TEXT_MATCH>FETCH>IXSCAN | description_text | False | 9 | 2314 | 2314 | 2314 |
| 1m | text | Q4_user_range | COLLSCAN | nan | True | 295 | 0 | 1000000 | 70 |
| 1m | text | Q5_active_price | COLLSCAN | nan | True | 283 | 0 | 1000000 | 540 |
| 1m | hashed | Q1_user_eq | FETCH>IXSCAN | user_id_hashed | False | 0 | 6 | 6 | 6 |
| 1m | hashed | Q2_cat_status_price | COLLSCAN | nan | True | 293 | 0 | 1000000 | 144 |
| 1m | hashed | Q4_user_range | COLLSCAN | nan | True | 298 | 0 | 1000000 | 70 |
| 1m | hashed | Q5_active_price | COLLSCAN | nan | True | 281 | 0 | 1000000 | 540 |
| 1m | partial | Q1_user_eq | COLLSCAN | nan | True | 262 | 0 | 1000000 | 6 |
| 1m | partial | Q2_cat_status_price | COLLSCAN | nan | True | 282 | 0 | 1000000 | 144 |
| 1m | partial | Q4_user_range | COLLSCAN | nan | True | 305 | 0 | 1000000 | 70 |
| 1m | partial | Q5_active_price | FETCH>IXSCAN | price_1 | False | 1 | 540 | 540 | 540 |
| 5m | none | Q1_user_eq | COLLSCAN | nan | True | 1511 | 0 | 5000000 | 9 |
| 5m | none | Q2_cat_status_price | COLLSCAN | nan | True | 1536 | 0 | 5000000 | 723 |
| 5m | none | Q4_user_range | COLLSCAN | nan | True | 1617 | 0 | 5000000 | 103 |
| 5m | none | Q5_active_price | COLLSCAN | nan | True | 1570 | 0 | 5000000 | 2532 |
| 5m | single | Q1_user_eq | FETCH>IXSCAN | user_id_1 | False | 0 | 9 | 9 | 9 |
| 5m | single | Q2_cat_status_price | COLLSCAN | nan | True | 1672 | 0 | 5000000 | 723 |
| 5m | single | Q4_user_range | FETCH>IXSCAN | user_id_1 | False | 0 | 103 | 103 | 103 |
| 5m | single | Q5_active_price | COLLSCAN | nan | True | 1495 | 0 | 5000000 | 2532 |
| 5m | compound | Q1_user_eq | COLLSCAN | nan | True | 1371 | 0 | 5000000 | 9 |
| 5m | compound | Q2_cat_status_price | FETCH>IXSCAN | category_1_status_1_price_1 | False | 2 | 723 | 723 | 723 |
| 5m | compound | Q4_user_range | COLLSCAN | nan | True | 1515 | 0 | 5000000 | 103 |
| 5m | compound | Q5_active_price | COLLSCAN | nan | True | 1429 | 0 | 5000000 | 2532 |
| 5m | text | Q1_user_eq | COLLSCAN | nan | True | 1339 | 0 | 5000000 | 9 |
| 5m | text | Q2_cat_status_price | COLLSCAN | nan | True | 1435 | 0 | 5000000 | 723 |
| 5m | text | Q3_text | TEXT_MATCH>FETCH>IXSCAN | description_text | False | 36 | 11544 | 11544 | 11544 |
| 5m | text | Q4_user_range | COLLSCAN | nan | True | 1494 | 0 | 5000000 | 103 |
| 5m | text | Q5_active_price | COLLSCAN | nan | True | 1561 | 0 | 5000000 | 2532 |
| 5m | hashed | Q1_user_eq | FETCH>IXSCAN | user_id_hashed | False | 2 | 9 | 9 | 9 |
| 5m | hashed | Q2_cat_status_price | COLLSCAN | nan | True | 1520 | 0 | 5000000 | 723 |
| 5m | hashed | Q4_user_range | COLLSCAN | nan | True | 1401 | 0 | 5000000 | 103 |
| 5m | hashed | Q5_active_price | COLLSCAN | nan | True | 1414 | 0 | 5000000 | 2532 |
| 5m | partial | Q1_user_eq | COLLSCAN | nan | True | 1251 | 0 | 5000000 | 9 |
| 5m | partial | Q2_cat_status_price | COLLSCAN | nan | True | 1486 | 0 | 5000000 | 723 |
| 5m | partial | Q4_user_range | COLLSCAN | nan | True | 1409 | 0 | 5000000 | 103 |
| 5m | partial | Q5_active_price | FETCH>IXSCAN | price_1 | False | 7 | 2532 | 2532 | 2532 |
| 100k | none | Q1_user_eq | COLLSCAN | nan | True | 33 | 0 | 100000 | 11 |
| 100k | none | Q2_cat_status_price | COLLSCAN | nan | True | 34 | 0 | 100000 | 14 |
| 100k | none | Q4_user_range | COLLSCAN | nan | True | 37 | 0 | 100000 | 117 |
| 100k | none | Q5_active_price | COLLSCAN | nan | True | 35 | 0 | 100000 | 62 |
| 100k | single | Q1_user_eq | FETCH>IXSCAN | user_id_1 | False | 0 | 11 | 11 | 11 |
| 100k | single | Q2_cat_status_price | COLLSCAN | nan | True | 32 | 0 | 100000 | 14 |
| 100k | single | Q4_user_range | FETCH>IXSCAN | user_id_1 | False | 0 | 117 | 117 | 117 |
| 100k | single | Q5_active_price | COLLSCAN | nan | True | 33 | 0 | 100000 | 62 |
| 100k | compound | Q1_user_eq | COLLSCAN | nan | True | 33 | 0 | 100000 | 11 |
| 100k | compound | Q2_cat_status_price | FETCH>IXSCAN | category_1_status_1_price_1 | False | 0 | 14 | 14 | 14 |
| 100k | compound | Q4_user_range | COLLSCAN | nan | True | 38 | 0 | 100000 | 117 |
| 100k | compound | Q5_active_price | COLLSCAN | nan | True | 38 | 0 | 100000 | 62 |
| 100k | text | Q1_user_eq | COLLSCAN | nan | True | 33 | 0 | 100000 | 11 |
| 100k | text | Q2_cat_status_price | COLLSCAN | nan | True | 32 | 0 | 100000 | 14 |
| 100k | text | Q3_text | TEXT_MATCH>FETCH>IXSCAN | description_text | False | 1 | 224 | 224 | 224 |
| 100k | text | Q4_user_range | COLLSCAN | nan | True | 40 | 0 | 100000 | 117 |
| 100k | text | Q5_active_price | COLLSCAN | nan | True | 34 | 0 | 100000 | 62 |
| 100k | hashed | Q1_user_eq | FETCH>IXSCAN | user_id_hashed | False | 0 | 11 | 11 | 11 |
| 100k | hashed | Q2_cat_status_price | COLLSCAN | nan | True | 32 | 0 | 100000 | 14 |
| 100k | hashed | Q4_user_range | COLLSCAN | nan | True | 38 | 0 | 100000 | 117 |
| 100k | hashed | Q5_active_price | COLLSCAN | nan | True | 34 | 0 | 100000 | 62 |
| 100k | partial | Q1_user_eq | COLLSCAN | nan | True | 33 | 0 | 100000 | 11 |
| 100k | partial | Q2_cat_status_price | COLLSCAN | nan | True | 33 | 0 | 100000 | 14 |
| 100k | partial | Q4_user_range | COLLSCAN | nan | True | 38 | 0 | 100000 | 117 |
| 100k | partial | Q5_active_price | FETCH>IXSCAN | price_1 | False | 0 | 62 | 62 | 62 |

### Index build time and size

| size | config | build_seconds | index_mb |
|---|---|---|---|
| 100k | none | 0.0 | 0.0 |
| 100k | single | 0.117 | 0.6 |
| 100k | compound | 0.137 | 1.8 |
| 100k | text | 1.535 | 16.9 |
| 100k | hashed | 0.132 | 0.9 |
| 100k | partial | 0.059 | 0.2 |
| 1m | none | 0.0 | 0.0 |
| 1m | single | 1.199 | 6.8 |
| 1m | compound | 1.595 | 17.6 |
| 1m | text | 15.18 | 127.3 |
| 1m | hashed | 1.286 | 9.6 |
| 1m | partial | 0.387 | 1.5 |
| 5m | none | 0.0 | 0.0 |
| 5m | single | 7.364 | 34.5 |
| 5m | compound | 8.555 | 88.5 |
| 5m | text | 75.857 | 528.7 |
| 5m | hashed | 7.783 | 48.7 |
| 5m | partial | 2.67 | 5.3 |

### Insert overhead vs no index (10K-doc batch)

| size | config | median_s | overhead_pct | docs_per_sec |
|---|---|---|---|---|
| 100k | compound | 0.072 | 52.8 | 139860.0 |
| 100k | hashed | 0.07 | 49.8 | 142653.0 |
| 100k | none | 0.047 | 0.0 | 213675.0 |
| 100k | partial | 0.049 | 3.8 | 205761.0 |
| 100k | single | 0.068 | 46.2 | 146199.0 |
| 100k | text | 0.365 | 679.5 | 27412.0 |
| 1m | compound | 0.086 | 74.1 | 116279.0 |
| 1m | hashed | 0.089 | 79.4 | 112867.0 |
| 1m | none | 0.049 | 0.0 | 202429.0 |
| 1m | partial | 0.057 | 14.6 | 176678.0 |
| 1m | single | 0.072 | 45.3 | 139276.0 |
| 1m | text | 1.598 | 3134.2 | 6259.0 |
| 5m | compound | 0.118 | 143.8 | 84746.0 |
| 5m | hashed | 0.079 | 62.8 | 126904.0 |
| 5m | none | 0.048 | 0.0 | 206612.0 |
| 5m | partial | 0.051 | 5.2 | 196464.0 |
| 5m | single | 0.095 | 97.1 | 104822.0 |
| 5m | text | 4.274 | 8731.2 | 2340.0 |

### Experiment C: number of indexes

| size | n_indexes | median_s | index_mb | docs_per_sec |
|---|---|---|---|---|
| 100k | 0 | 0.071 | 0.0 | 141343.0 |
| 100k | 1 | 0.103 | 0.602 | 97466.0 |
| 100k | 3 | 0.158 | 2.687 | 63131.0 |
| 100k | 5 | 0.192 | 4.358 | 51948.0 |
| 100k | 10 | 0.401 | 13.144 | 24959.0 |
| 1m | 0 | 0.049 | 0.0 | 205761.0 |
| 1m | 1 | 0.073 | 6.767 | 137741.0 |
| 1m | 3 | 0.137 | 28.664 | 72886.0 |
| 1m | 5 | 0.186 | 55.693 | 53821.0 |
| 1m | 10 | 0.485 | 144.908 | 20631.0 |