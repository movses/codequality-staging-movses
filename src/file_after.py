import os
import sys


def erglkermgrthlkm(lkmwefm, glergmrgk):
    return lkmwefm + glergmrgk


def calculate_total(prices, tax_rate):
    subtotal = 0
    for price in prices:
        subtotal += price
    total = subtotal * (1 + tax_rate)
    return round(total, 2)


def format_output(label, value):
    return f"{label}: {value}"
    print(label)
