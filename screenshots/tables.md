### Decision table: fastest index per query

| size | query | best_config | best_median_ms | speedup_vs_none | index_mb | insert_overhead_pct |
|---|---|---|---|---|---|---|
| 100k | Q1_user_eq | single | 0.885 | 65.9 | 0.6 | 26.0 |
| 100k | Q2_cat_status_price | compound | 0.977 | 62.6 | 1.8 | 46.8 |
| 100k | Q3_text | text | 2.817 | n/a | 16.9 | 638.6 |
| 100k | Q4_user_range | single | 1.776 | 39.8 | 0.6 | 26.0 |
| 100k | Q5_active_price | partial | 1.068 | 54.6 | 0.2 | -1.1 |
| 1m | Q1_user_eq | single | 0.942 | 542.2 | 6.8 | 45.3 |
| 1m | Q2_cat_status_price | compound | 2.493 | 253.0 | 17.6 | 74.1 |
| 1m | Q3_text | text | 21.546 | n/a | 127.3 | 3134.2 |
| 1m | Q4_user_range | single | 1.658 | 395.6 | 6.8 | 45.3 |
| 1m | Q5_active_price | partial | 4.006 | 142.9 | 1.5 | 14.6 |
| 5m | Q1_user_eq | hashed | 0.988 | 2375.7 | 48.7 | 83.5 |
| 5m | Q2_cat_status_price | compound | 6.092 | 429.2 | 88.5 | 28.6 |
| 5m | Q3_text | text | 81.966 | n/a | 528.7 | 9836.5 |
| 5m | Q4_user_range | single | 1.716 | 1700.0 | 34.5 | 99.5 |
| 5m | Q5_active_price | partial | 16.71 | 155.7 | 5.3 | 8.7 |

### Read latency summary (ms)

| size | config | query | median_ms | std_ms | mean_ms | p95_ms | n | qps |
|---|---|---|---|---|---|---|---|---|
| 100k | compound | Q1_user_eq | 50.983 | 1.726 | 51.287 | 56.797 | 25 | 19.498 |
| 100k | compound | Q2_cat_status_price | 0.977 | 0.037 | 1.004 | 1.199 | 150 | 996.208 |
| 100k | compound | Q4_user_range | 62.325 | 4.124 | 63.016 | 72.324 | 25 | 15.869 |
| 100k | compound | Q5_active_price | 55.723 | 2.318 | 56.244 | 63.664 | 25 | 17.78 |
| 100k | hashed | Q1_user_eq | 0.892 | 0.031 | 0.93 | 1.087 | 150 | 1074.845 |
| 100k | hashed | Q2_cat_status_price | 53.378 | 2.266 | 54.685 | 62.994 | 25 | 18.287 |
| 100k | hashed | Q4_user_range | 61.474 | 4.677 | 61.952 | 71.076 | 25 | 16.142 |
| 100k | hashed | Q5_active_price | 55.084 | 1.87 | 56.053 | 64.585 | 25 | 17.84 |
| 100k | none | Q1_user_eq | 58.361 | 4.419 | 59.833 | 82.376 | 25 | 16.713 |
| 100k | none | Q2_cat_status_price | 61.199 | 4.504 | 63.742 | 79.768 | 25 | 15.688 |
| 100k | none | Q4_user_range | 70.65 | 4.252 | 72.434 | 101.641 | 25 | 13.806 |
| 100k | none | Q5_active_price | 58.365 | 3.477 | 59.386 | 71.995 | 25 | 16.839 |
| 100k | partial | Q1_user_eq | 61.067 | 9.1 | 66.878 | 136.782 | 25 | 14.953 |
| 100k | partial | Q2_cat_status_price | 55.287 | 2.064 | 57.474 | 67.398 | 25 | 17.399 |
| 100k | partial | Q4_user_range | 63.719 | 3.912 | 63.709 | 73.552 | 25 | 15.696 |
| 100k | partial | Q5_active_price | 1.068 | 0.068 | 1.132 | 1.406 | 150 | 883.772 |
| 100k | single | Q1_user_eq | 0.885 | 0.018 | 0.9 | 1.066 | 150 | 1111.333 |
| 100k | single | Q2_cat_status_price | 56.862 | 3.894 | 58.253 | 76.499 | 25 | 17.166 |
| 100k | single | Q4_user_range | 1.776 | 0.519 | 2.191 | 3.804 | 150 | 456.375 |
| 100k | single | Q5_active_price | 54.877 | 3.625 | 56.119 | 61.407 | 25 | 17.819 |
| 100k | text | Q1_user_eq | 50.752 | 2.114 | 52.333 | 60.36 | 25 | 19.108 |
| 100k | text | Q2_cat_status_price | 54.468 | 2.598 | 55.476 | 62.393 | 25 | 18.026 |
| 100k | text | Q3_text | 2.817 | 0.039 | 2.902 | 3.586 | 150 | 344.534 |
| 100k | text | Q4_user_range | 64.633 | 4.301 | 63.362 | 72.276 | 25 | 15.782 |
| 100k | text | Q5_active_price | 54.734 | 2.728 | 58.704 | 70.431 | 25 | 17.035 |
| 1m | compound | Q1_user_eq | 513.257 | 6.579 | 515.372 | 553.314 | 25 | 1.94 |
| 1m | compound | Q2_cat_status_price | 2.493 | 0.107 | 2.552 | 3.027 | 150 | 391.853 |
| 1m | compound | Q4_user_range | 631.415 | 24.498 | 629.773 | 711.367 | 25 | 1.588 |
| 1m | compound | Q5_active_price | 580.626 | 8.673 | 580.309 | 599.132 | 25 | 1.723 |
| 1m | hashed | Q1_user_eq | 0.962 | 0.026 | 0.964 | 1.092 | 150 | 1037.646 |
| 1m | hashed | Q2_cat_status_price | 568.42 | 16.007 | 576.413 | 629.57 | 25 | 1.735 |
| 1m | hashed | Q4_user_range | 643.717 | 68.248 | 650.34 | 818.168 | 25 | 1.538 |
| 1m | hashed | Q5_active_price | 538.615 | 45.17 | 563.126 | 647.102 | 25 | 1.776 |
| 1m | none | Q1_user_eq | 510.735 | 7.532 | 511.821 | 527.962 | 25 | 1.954 |
| 1m | none | Q2_cat_status_price | 630.607 | 55.807 | 654.589 | 765.03 | 25 | 1.528 |
| 1m | none | Q4_user_range | 655.98 | 71.827 | 689.547 | 842.117 | 25 | 1.45 |
| 1m | none | Q5_active_price | 572.32 | 8.976 | 582.16 | 651.678 | 25 | 1.718 |
| 1m | partial | Q1_user_eq | 469.917 | 42.393 | 484.33 | 561.408 | 25 | 2.065 |
| 1m | partial | Q2_cat_status_price | 506.831 | 20.884 | 521.721 | 600.124 | 25 | 1.917 |
| 1m | partial | Q4_user_range | 565.607 | 74.872 | 591.738 | 745.769 | 25 | 1.69 |
| 1m | partial | Q5_active_price | 4.006 | 0.096 | 4.139 | 5.172 | 150 | 241.625 |
| 1m | single | Q1_user_eq | 0.942 | 0.062 | 0.985 | 1.258 | 150 | 1015.634 |
| 1m | single | Q2_cat_status_price | 592.399 | 7.051 | 590.942 | 613.42 | 25 | 1.692 |
| 1m | single | Q4_user_range | 1.658 | 0.243 | 1.785 | 2.572 | 150 | 560.295 |
| 1m | single | Q5_active_price | 578.195 | 8.55 | 580.317 | 607.015 | 25 | 1.723 |
| 1m | text | Q1_user_eq | 525.952 | 39.817 | 549.355 | 667.316 | 25 | 1.82 |
| 1m | text | Q2_cat_status_price | 622.601 | 88.005 | 668.288 | 817.296 | 25 | 1.496 |
| 1m | text | Q3_text | 21.546 | 1.012 | 22.538 | 29.945 | 150 | 44.37 |
| 1m | text | Q4_user_range | 607.838 | 41.203 | 634.078 | 729.768 | 25 | 1.577 |
| 1m | text | Q5_active_price | 599.496 | 39.684 | 623.479 | 790.631 | 25 | 1.604 |
| 5m | compound | Q1_user_eq | 2281.438 | 123.197 | 2345.942 | 2633.016 | 25 | 0.426 |
| 5m | compound | Q2_cat_status_price | 6.092 | 0.081 | 6.168 | 6.707 | 150 | 162.138 |
| 5m | compound | Q4_user_range | 2902.865 | 283.656 | 2906.778 | 3310.732 | 25 | 0.344 |
| 5m | compound | Q5_active_price | 2578.521 | 37.42 | 2576.473 | 2687.292 | 25 | 0.388 |
| 5m | hashed | Q1_user_eq | 0.988 | 0.036 | 1.037 | 1.239 | 150 | 964.68 |
| 5m | hashed | Q2_cat_status_price | 2592.264 | 37.559 | 2589.149 | 2694.46 | 25 | 0.386 |
| 5m | hashed | Q4_user_range | 2869.218 | 199.16 | 2871.204 | 3201.312 | 25 | 0.348 |
| 5m | hashed | Q5_active_price | 2561.672 | 21.865 | 2576.015 | 2635.908 | 25 | 0.388 |
| 5m | none | Q1_user_eq | 2347.226 | 491.073 | 2635.585 | 3565.899 | 25 | 0.379 |
| 5m | none | Q2_cat_status_price | 2614.91 | 41.58 | 2604.287 | 2665.364 | 25 | 0.384 |
| 5m | none | Q4_user_range | 2917.205 | 173.502 | 2868.067 | 3213.67 | 25 | 0.349 |
| 5m | none | Q5_active_price | 2601.153 | 29.737 | 2597.441 | 2698.691 | 25 | 0.385 |
| 5m | partial | Q1_user_eq | 2306.025 | 33.11 | 2312.146 | 2440.285 | 25 | 0.432 |
| 5m | partial | Q2_cat_status_price | 2592.54 | 50.675 | 2615.419 | 3213.689 | 25 | 0.382 |
| 5m | partial | Q4_user_range | 2890.667 | 188.449 | 2887.804 | 3333.816 | 25 | 0.346 |
| 5m | partial | Q5_active_price | 16.71 | 0.337 | 17.054 | 20.257 | 150 | 58.636 |
| 5m | single | Q1_user_eq | 1.019 | 0.058 | 1.042 | 1.287 | 150 | 959.969 |
| 5m | single | Q2_cat_status_price | 2567.871 | 122.213 | 2602.468 | 3052.4 | 25 | 0.384 |
| 5m | single | Q4_user_range | 1.716 | 0.327 | 1.934 | 2.551 | 150 | 517.134 |
| 5m | single | Q5_active_price | 2617.433 | 58.592 | 2644.078 | 2762.878 | 25 | 0.378 |
| 5m | text | Q1_user_eq | 2359.492 | 35.86 | 2374.801 | 2488.107 | 25 | 0.421 |
| 5m | text | Q2_cat_status_price | 2581.742 | 52.341 | 2609.089 | 2892.257 | 25 | 0.383 |
| 5m | text | Q3_text | 81.966 | 6.379 | 86.26 | 107.016 | 150 | 11.593 |
| 5m | text | Q4_user_range | 2986.089 | 129.265 | 2963.707 | 3499.181 | 25 | 0.337 |
| 5m | text | Q5_active_price | 2593.192 | 51.016 | 2576.585 | 2660.293 | 25 | 0.388 |

### explain() summary

| size | config | query | plan | index_used | collscan | execution_ms | keys_examined | docs_examined | n_returned |
|---|---|---|---|---|---|---|---|---|---|
| 100k | none | Q1_user_eq | COLLSCAN | nan | True | 54 | 0 | 100000 | 11 |
| 100k | none | Q2_cat_status_price | COLLSCAN | nan | True | 59 | 0 | 100000 | 14 |
| 100k | none | Q4_user_range | COLLSCAN | nan | True | 56 | 0 | 100000 | 117 |
| 100k | none | Q5_active_price | COLLSCAN | nan | True | 73 | 0 | 100000 | 62 |
| 100k | single | Q1_user_eq | FETCH>IXSCAN | user_id_1 | False | 0 | 11 | 11 | 11 |
| 100k | single | Q2_cat_status_price | COLLSCAN | nan | True | 67 | 0 | 100000 | 14 |
| 100k | single | Q4_user_range | FETCH>IXSCAN | user_id_1 | False | 0 | 117 | 117 | 117 |
| 100k | single | Q5_active_price | COLLSCAN | nan | True | 58 | 0 | 100000 | 62 |
| 100k | compound | Q1_user_eq | COLLSCAN | nan | True | 68 | 0 | 100000 | 11 |
| 100k | compound | Q2_cat_status_price | FETCH>IXSCAN | category_1_status_1_price_1 | False | 0 | 14 | 14 | 14 |
| 100k | compound | Q4_user_range | COLLSCAN | nan | True | 60 | 0 | 100000 | 117 |
| 100k | compound | Q5_active_price | COLLSCAN | nan | True | 59 | 0 | 100000 | 62 |
| 100k | text | Q1_user_eq | COLLSCAN | nan | True | 64 | 0 | 100000 | 11 |
| 100k | text | Q2_cat_status_price | COLLSCAN | nan | True | 53 | 0 | 100000 | 14 |
| 100k | text | Q3_text | TEXT_MATCH>FETCH>IXSCAN | description_text | False | 1 | 224 | 224 | 224 |
| 100k | text | Q4_user_range | COLLSCAN | nan | True | 58 | 0 | 100000 | 117 |
| 100k | text | Q5_active_price | COLLSCAN | nan | True | 81 | 0 | 100000 | 62 |
| 100k | hashed | Q1_user_eq | FETCH>IXSCAN | user_id_hashed | False | 0 | 11 | 11 | 11 |
| 100k | hashed | Q2_cat_status_price | COLLSCAN | nan | True | 66 | 0 | 100000 | 14 |
| 100k | hashed | Q4_user_range | COLLSCAN | nan | True | 62 | 0 | 100000 | 117 |
| 100k | hashed | Q5_active_price | COLLSCAN | nan | True | 62 | 0 | 100000 | 62 |
| 100k | partial | Q1_user_eq | COLLSCAN | nan | True | 83 | 0 | 100000 | 11 |
| 100k | partial | Q2_cat_status_price | COLLSCAN | nan | True | 52 | 0 | 100000 | 14 |
| 100k | partial | Q4_user_range | COLLSCAN | nan | True | 56 | 0 | 100000 | 117 |
| 100k | partial | Q5_active_price | FETCH>IXSCAN | price_1 | False | 0 | 62 | 62 | 62 |
| 1m | none | Q1_user_eq | COLLSCAN | nan | True | 560 | 0 | 1000000 | 6 |
| 1m | none | Q2_cat_status_price | COLLSCAN | nan | True | 620 | 0 | 1000000 | 144 |
| 1m | none | Q4_user_range | COLLSCAN | nan | True | 598 | 0 | 1000000 | 70 |
| 1m | none | Q5_active_price | COLLSCAN | nan | True | 609 | 0 | 1000000 | 540 |
| 1m | single | Q1_user_eq | FETCH>IXSCAN | user_id_1 | False | 0 | 6 | 6 | 6 |
| 1m | single | Q2_cat_status_price | COLLSCAN | nan | True | 595 | 0 | 1000000 | 144 |
| 1m | single | Q4_user_range | FETCH>IXSCAN | user_id_1 | False | 0 | 70 | 70 | 70 |
| 1m | single | Q5_active_price | COLLSCAN | nan | True | 590 | 0 | 1000000 | 540 |
| 1m | compound | Q1_user_eq | COLLSCAN | nan | True | 532 | 0 | 1000000 | 6 |
| 1m | compound | Q2_cat_status_price | FETCH>IXSCAN | category_1_status_1_price_1 | False | 1 | 144 | 144 | 144 |
| 1m | compound | Q4_user_range | COLLSCAN | nan | True | 623 | 0 | 1000000 | 70 |
| 1m | compound | Q5_active_price | COLLSCAN | nan | True | 583 | 0 | 1000000 | 540 |
| 1m | text | Q1_user_eq | COLLSCAN | nan | True | 576 | 0 | 1000000 | 6 |
| 1m | text | Q2_cat_status_price | COLLSCAN | nan | True | 616 | 0 | 1000000 | 144 |
| 1m | text | Q3_text | TEXT_MATCH>FETCH>IXSCAN | description_text | False | 15 | 2314 | 2314 | 2314 |
| 1m | text | Q4_user_range | COLLSCAN | nan | True | 631 | 0 | 1000000 | 70 |
| 1m | text | Q5_active_price | COLLSCAN | nan | True | 612 | 0 | 1000000 | 540 |
| 1m | hashed | Q1_user_eq | FETCH>IXSCAN | user_id_hashed | False | 0 | 6 | 6 | 6 |
| 1m | hashed | Q2_cat_status_price | COLLSCAN | nan | True | 593 | 0 | 1000000 | 144 |
| 1m | hashed | Q4_user_range | COLLSCAN | nan | True | 640 | 0 | 1000000 | 70 |
| 1m | hashed | Q5_active_price | COLLSCAN | nan | True | 697 | 0 | 1000000 | 540 |
| 1m | partial | Q1_user_eq | COLLSCAN | nan | True | 481 | 0 | 1000000 | 6 |
| 1m | partial | Q2_cat_status_price | COLLSCAN | nan | True | 531 | 0 | 1000000 | 144 |
| 1m | partial | Q4_user_range | COLLSCAN | nan | True | 565 | 0 | 1000000 | 70 |
| 1m | partial | Q5_active_price | FETCH>IXSCAN | price_1 | False | 2 | 540 | 540 | 540 |
| 5m | none | Q1_user_eq | COLLSCAN | nan | True | 2917 | 0 | 5000000 | 9 |
| 5m | none | Q2_cat_status_price | COLLSCAN | nan | True | 3028 | 0 | 5000000 | 723 |
| 5m | none | Q4_user_range | COLLSCAN | nan | True | 3181 | 0 | 5000000 | 103 |
| 5m | none | Q5_active_price | COLLSCAN | nan | True | 2955 | 0 | 5000000 | 2532 |
| 5m | single | Q1_user_eq | FETCH>IXSCAN | user_id_1 | False | 1 | 9 | 9 | 9 |
| 5m | single | Q2_cat_status_price | COLLSCAN | nan | True | 3206 | 0 | 5000000 | 723 |
| 5m | single | Q4_user_range | FETCH>IXSCAN | user_id_1 | False | 1 | 103 | 103 | 103 |
| 5m | single | Q5_active_price | COLLSCAN | nan | True | 2997 | 0 | 5000000 | 2532 |
| 5m | compound | Q1_user_eq | COLLSCAN | nan | True | 2354 | 0 | 5000000 | 9 |
| 5m | compound | Q2_cat_status_price | FETCH>IXSCAN | category_1_status_1_price_1 | False | 3 | 723 | 723 | 723 |
| 5m | compound | Q4_user_range | COLLSCAN | nan | True | 2627 | 0 | 5000000 | 103 |
| 5m | compound | Q5_active_price | COLLSCAN | nan | True | 2627 | 0 | 5000000 | 2532 |
| 5m | text | Q1_user_eq | COLLSCAN | nan | True | 2389 | 0 | 5000000 | 9 |
| 5m | text | Q2_cat_status_price | COLLSCAN | nan | True | 2659 | 0 | 5000000 | 723 |
| 5m | text | Q3_text | TEXT_MATCH>FETCH>IXSCAN | description_text | False | 52 | 11544 | 11544 | 11544 |
| 5m | text | Q4_user_range | COLLSCAN | nan | True | 2600 | 0 | 5000000 | 103 |
| 5m | text | Q5_active_price | COLLSCAN | nan | True | 2641 | 0 | 5000000 | 2532 |
| 5m | hashed | Q1_user_eq | FETCH>IXSCAN | user_id_hashed | False | 2 | 9 | 9 | 9 |
| 5m | hashed | Q2_cat_status_price | COLLSCAN | nan | True | 2771 | 0 | 5000000 | 723 |
| 5m | hashed | Q4_user_range | COLLSCAN | nan | True | 2615 | 0 | 5000000 | 103 |
| 5m | hashed | Q5_active_price | COLLSCAN | nan | True | 2623 | 0 | 5000000 | 2532 |
| 5m | partial | Q1_user_eq | COLLSCAN | nan | True | 2317 | 0 | 5000000 | 9 |
| 5m | partial | Q2_cat_status_price | COLLSCAN | nan | True | 2596 | 0 | 5000000 | 723 |
| 5m | partial | Q4_user_range | COLLSCAN | nan | True | 2597 | 0 | 5000000 | 103 |
| 5m | partial | Q5_active_price | FETCH>IXSCAN | price_1 | False | 10 | 2532 | 2532 | 2532 |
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
| 100k | single | 0.231 | 0.6 |
| 100k | compound | 0.275 | 1.8 |
| 100k | text | 2.546 | 16.9 |
| 100k | hashed | 0.234 | 0.9 |
| 100k | partial | 0.099 | 0.2 |
| 1m | none | 0.0 | 0.0 |
| 1m | single | 2.18 | 6.8 |
| 1m | compound | 2.877 | 17.6 |
| 1m | text | 27.004 | 127.3 |
| 1m | hashed | 2.631 | 9.6 |
| 1m | partial | 0.704 | 1.5 |
| 5m | none | 0.0 | 0.0 |
| 5m | single | 13.034 | 34.5 |
| 5m | compound | 16.248 | 88.5 |
| 5m | text | 133.161 | 528.7 |
| 5m | hashed | 13.891 | 48.7 |
| 5m | partial | 3.438 | 5.3 |

### Insert overhead vs no index (10K-doc batch)

| size | config | median_s | overhead_pct | docs_per_sec |
|---|---|---|---|---|
| 100k | compound | 0.145 | 46.8 | 68871.0 |
| 100k | hashed | 0.132 | 33.7 | 75643.0 |
| 100k | none | 0.099 | 0.0 | 101112.0 |
| 100k | partial | 0.098 | -1.1 | 102249.0 |
| 100k | single | 0.125 | 26.0 | 80257.0 |
| 100k | text | 0.73 | 638.6 | 13689.0 |
| 1m | compound | 0.086 | 74.1 | 116279.0 |
| 1m | hashed | 0.089 | 79.4 | 112867.0 |
| 1m | none | 0.049 | 0.0 | 202429.0 |
| 1m | partial | 0.057 | 14.6 | 176678.0 |
| 1m | single | 0.072 | 45.3 | 139276.0 |
| 1m | text | 1.598 | 3134.2 | 6259.0 |
| 5m | compound | 0.125 | 28.6 | 80192.0 |
| 5m | hashed | 0.178 | 83.5 | 56180.0 |
| 5m | none | 0.097 | 0.0 | 103093.0 |
| 5m | partial | 0.105 | 8.7 | 94877.0 |
| 5m | single | 0.194 | 99.5 | 51680.0 |
| 5m | text | 9.638 | 9836.5 | 1038.0 |

### Experiment C: number of indexes

| size | n_indexes | median_s | index_mb | docs_per_sec |
|---|---|---|---|---|
| 100k | 0 | 0.071 | 0.0 | 141343.0 |
| 100k | 1 | 0.103 | 0.602 | 97466.0 |
| 100k | 3 | 0.158 | 2.687 | 63131.0 |
| 100k | 5 | 0.192 | 4.358 | 51948.0 |
| 100k | 10 | 0.401 | 13.144 | 24959.0 |
| 1m | 0 | 0.081 | 0.0 | 123916.0 |
| 1m | 1 | 0.169 | 6.767 | 59172.0 |
| 1m | 3 | 0.276 | 24.24 | 36271.0 |
| 1m | 5 | 0.322 | 52.867 | 31066.0 |
| 1m | 10 | 0.954 | 142.287 | 10480.0 |