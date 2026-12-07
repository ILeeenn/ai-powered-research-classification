"""Portfolio illustration using synthetic text; not original research code."""

import pandas as pd


def quality_summary(frame: pd.DataFrame) -> pd.Series:
    """Report generic text-data quality indicators."""
    text = frame["text"].astype("string")

    return pd.Series({
        "records": len(frame),
        "missing_text": int(text.isna().sum()),
        "blank_text": int(text.str.strip().eq("").sum()),
        "duplicate_text": int(text.duplicated().sum()),
    })


if __name__ == "__main__":
    sample = pd.DataFrame({
        "text": [
            "Synthetic example A",
            "Synthetic example B",
            None
        ]
    })

    print(quality_summary(sample))
