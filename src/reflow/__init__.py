"""Reflow: an agent for recovering failed Razorpay payments.

Reflow triages failed test-mode Razorpay payments into root causes,
selects a bounded recovery action for each group, executes that
action against the Razorpay test-mode APIs, and reports the measured
recovery rate against a baseline.
"""

__version__ = "0.1.0"

__all__ = ["__version__"]
