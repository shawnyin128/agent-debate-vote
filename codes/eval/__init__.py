"""Eval-framework adapters: Dataset + Judge protocols and concrete
implementations for the phase-mapping experiments.
"""
from codes.eval.base import (
    CodeQuestion,
    Dataset,
    Judge,
    JudgeResult,
    TestCase,
)

__all__ = [
    "CodeQuestion",
    "Dataset",
    "Judge",
    "JudgeResult",
    "TestCase",
]
