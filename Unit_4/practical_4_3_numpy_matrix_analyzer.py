# Name: Aditya Pratap Singh
# Roll Number: RU-25-10105
# Unit: Unit 4
# Question Number: 4.3

"""NumPy Numerical Sales Matrix Analyzer with reshaping, slicing, broadcasting & masking."""

import numpy as np


def main() -> None:
    """Simulate a 30-day x 4-store dataset and demonstrate NumPy matrix analytics."""
    rng = np.random.default_rng(seed=42)
    store_names = ["North_Store", "South_Store", "East_Store", "West_Store"]

    # Create 1D array of 120 random values and reshape into (30, 4) and (3, 10, 4)
    raw_1d = np.round(rng.uniform(2500.0, 9500.0, size=120), 2)
    # Inject a few high outliers and invalid readings to test percentile & masked median imputation
    raw_1d[[17, 54, 103]] = [16500.0, 18200.0, 15900.0]
    raw_1d[[8, 45, 99]] = [-150.0, np.nan, -999.0]

    matrix_30x4 = raw_1d.reshape(30, 4)
    period_view_3x10x4 = matrix_30x4.reshape(3, 10, 4)

    print("=== NumPy 30-Day Store Sales Matrix Analyzer ===")
    print(f"1D Array Shape       : {raw_1d.shape}")
    print(f"Daily Matrix Shape   : {matrix_30x4.shape}")
    print(f"10-Day Period View   : {period_view_3x10x4.shape}")

    # Replace invalid values (NaN or <= 0) with masked column medians
    cleaned = matrix_30x4.copy()
    invalid_mask = np.isnan(cleaned) | (cleaned <= 0)
    masked_matrix = np.ma.masked_array(cleaned, mask=invalid_mask)
    store_medians = np.ma.median(masked_matrix, axis=0)

    for col_idx in range(cleaned.shape[1]):
        col_invalid = invalid_mask[:, col_idx]
        cleaned[col_invalid, col_idx] = float(store_medians[col_idx])

    print(f"\nInvalid Entries Replaced: {int(np.sum(invalid_mask))}")
    print("Store Medians Used      :", np.round(store_medians.data, 2))

    # Column-wise (store) and row-wise (daily) statistics
    col_sum = np.sum(cleaned, axis=0)
    col_mean = np.mean(cleaned, axis=0)
    col_std = np.std(cleaned, axis=0)
    best_day_per_store = np.argmax(cleaned, axis=0) + 1

    row_sum = np.sum(cleaned, axis=1)
    row_mean = np.mean(cleaned, axis=1)
    best_store_per_day = np.argmax(cleaned, axis=1)

    print("\n--- Store-Wise (Column) Statistics ---")
    for idx, name in enumerate(store_names):
        print(
            f"{name:<12} | Sum: {col_sum[idx]:>10.2f} | Mean: {col_mean[idx]:>8.2f} | "
            f"Std: {col_std[idx]:>8.2f} | Peak Day: Day {best_day_per_store[idx]}"
        )

    print("\n--- Daily (Row) Statistics (First 5 Days) ---")
    for day in range(5):
        top_store = store_names[int(best_store_per_day[day])]
        print(
            f"Day {day + 1:02d} | Total: {row_sum[day]:>9.2f} | "
            f"Mean: {row_mean[day]:>8.2f} | Top Store: {top_store}"
        )

    # Slicing: Week 1 (days 1-7) and Period 2 (days 11-20) for East & West stores
    week_1_slice = cleaned[:7, :]
    period_2_east_west = period_view_3x10x4[1, :, 2:4]
    print(f"\nWeek 1 Slice Mean (Days 1-7)          : {np.mean(week_1_slice):.2f}")
    print(f"Period 2 East & West Mean (Days 11-20): {np.mean(period_2_east_west):.2f}")

    # Boolean indexing for outliers above the 90th percentile
    p90 = float(np.percentile(cleaned, 90))
    outlier_mask = cleaned > p90
    outlier_values = cleaned[outlier_mask]
    outlier_coords = np.argwhere(outlier_mask)
    print(f"\n90th Percentile Threshold: {p90:.2f}")
    print(f"Outliers Count (> P90)   : {len(outlier_values)}")
    for (day_idx, store_idx), val in zip(outlier_coords[:5], outlier_values[:5]):
        print(f"  Day {day_idx + 1:02d}, {store_names[store_idx]}: {val:.2f}")

    # Broadcasting: daily percentage share per store & 18% GST adjustment
    daily_pct_share = (cleaned / row_sum[:, np.newaxis]) * 100.0
    tax_multipliers = np.array([1.18, 1.18, 1.12, 1.18])
    with_tax = cleaned * tax_multipliers

    print("\n--- Broadcasting Results (Day 1 Sample) ---")
    print("Day 1 Percentage Share (%):", np.round(daily_pct_share[0], 2))
    print("Day 1 Sales After Tax     :", np.round(with_tax[0], 2))


if __name__ == "__main__":
    main()
