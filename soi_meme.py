# -*- coding: utf-8 -*-
"""
Created on Mon Sep 29 11:11:50 2025

@author: eleve
"""

def funA(n):
    if n==0:
        return 0
    else:
        return n +funA(n-1)
    