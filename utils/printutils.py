# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.17.3
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---


# %%

def drawLine():
    print("├──────────────────────────────────────┤")


def alignTextCenter(text: str, width: int = 38):
    return f"│{text.center(width)} │"


def alignTextLeft(text: str, width: int = 38):
    return f"│{text.ljust(width)}│"
