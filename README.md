# AI-Powered Scientific Research Classification and SDG Mapping

[العربية](README_AR.md)

## Overview

A collaborative academic project that evolved into a research paper exploring automated organization of scientific literature through natural language processing and explainable AI. The research supports the broader objectives of SDG 4: Quality Education.

## Research Objectives

- Automatically classify scientific abstracts into multiple academic domains.
- Extract representative keywords from research text.
- Explore alignment with Sustainable Development Goals through rule-based mapping.
- Interpret model predictions and investigate classification errors.

## Methodology

The research follows CRISP-DM, covering data understanding, preparation, modeling, evaluation and prototype deployment. It uses scientific titles and abstracts from an arXiv dataset distributed through Kaggle.

## Models and Evaluation

- TF-IDF + Linear SVM
- BERT embeddings + Logistic Regression
- DistilBERT embeddings + Logistic Regression

The models use a one-vs-rest multi-label classification approach. Evaluation includes subset accuracy, precision, recall and micro/macro F1. LIME supports local interpretation of predictions. YAKE is used for keyword extraction.

## Research Findings

The final research paper reports that TF-IDF + Linear SVM achieved the highest micro-F1, while BERT embeddings + Logistic Regression achieved the highest macro-F1 and subset accuracy.

Rare labels and overlapping terminology remain challenges. SDG mapping is heuristic and has not been validated against expert annotations.

## Technologies

Python · pandas · NumPy · scikit-learn · sentence-transformers · LIME · YAKE · Matplotlib



## Portfolio Scope

This repository is a curated research portfolio, not an open-source release or reproducibility package.

The Python files are independently written demonstrations using synthetic inputs; they do not implement the original research pipeline or reproduce its results.

Original code, datasets, trained models, mapping rules and experimental configurations are not included.

## Research Attribution and Rights

This is collaborative academic research. No individual ownership of the team's contributions is asserted.

Publication metadata and individual contributions may be added after verification.

See LICENSE. Public sharing is subject to coauthor approval and applicable publication terms.
