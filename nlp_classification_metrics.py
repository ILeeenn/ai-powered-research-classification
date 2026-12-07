"""Generic evaluation illustration; not the research pipeline or its results."""

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    hamming_loss
)


def evaluation_summary(actual, predicted):
    return {
        "subset_accuracy": accuracy_score(
            actual, predicted
        ),
        "micro_f1": f1_score(
            actual, predicted,
            average="micro",
            zero_division=0
        ),
        "macro_f1": f1_score(
            actual, predicted,
            average="macro",
            zero_division=0
        ),
        "hamming_loss": hamming_loss(
            actual, predicted
        ),
    }


if __name__ == "__main__":
    # Synthetic labels unrelated to the research results.
    actual = [[1, 0], [1, 1], [0, 1]]
    predicted = [[1, 0], [1, 0], [0, 1]]

    print(evaluation_summary(actual, predicted))
