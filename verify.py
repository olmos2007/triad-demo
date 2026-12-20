"""Run with python3 verify.py. Only synthetic aggregates are used.

This checks the arithmetic of the reported counts and rounded Brier scores.
Rerunning the forecast or recomputing Brier from scratch would require
individual forecasts and outcomes. Confusion counts alone lose those probabilities.
"""


def report(name, total, positives, tp, fp, fn):
    tn = total - tp - fp - fn
    assert min(tp, fp, fn, tn) >= 0 and tp + fn == positives
    assert tp + fp > 0 and 0 < positives < total
    precision = tp / (tp + fp)
    recall = tp / positives
    f1 = 2 * tp / (2 * tp + fp + fn)
    false_positive_rate = fp / (fp + tn)
    print(f"{name:14} {tp:5} {fp:5} {fn:5} {tn:5}   {precision:7.2%} "
          f"{recall:7.2%} {f1:7.2%} {false_positive_rate:8.2%}")


def main():
    print("Synthetic holdout | 16,259 scored windows | review if probability >= 0.65")
    print("Target event | sum of the next two counts >= 4")
    header = "Method            TP    FP    FN    TN   Precision Recall     F1      FPR"
    print(header)
    fast = (2343, 627, 3678)
    mixture = (2380, 680, 3641)
    report("Fixed fast", 16259, 6021, *fast)
    report("Mixture", 16259, 6021, *mixture)
    print(f"Mixture adds {mixture[0] - fast[0]} true and {mixture[1] - fast[1]} false reviews.")

    # Pooled probability scores, independent of the review threshold.
    baseline, candidate = 0.184619, 0.181251
    assert 0 <= candidate < baseline <= 1
    gain = baseline - candidate
    print(f"Brier {baseline:.6f} -> {candidate:.6f} | drop {gain:.6f} ({gain / baseline:.2%})")

    print("\nSynthetic location test | 12,000 points per setting | boundary oversampled")
    print("Positive means inside the target area. Nearby alerts are disabled.")
    for setting, point, edge in (
        ("Error within reported radius", (5538, 426, 470), (6008, 1978, 0)),
        ("Error up to twice reported radius", (4964, 722, 1044), (5804, 1793, 204)),
    ):
        print(setting)
        print(header)
        report("District", 12000, 6008, 6008, 5992, 0)
        report("Point only", 12000, 6008, *point)
        report("Allow margin", 12000, 6008, *edge)
        assert point[2] - edge[2] == edge[0] - point[0]
        print(f"Margin vs point | {point[2] - edge[2]} fewer misses, "
              f"{edge[1] - point[1]} extra out-of-area deliveries.")


if __name__ == "__main__":
    main()
