# -*- coding: utf-8 -*-
"""
Created on Fri Apr  3 20:39:21 2026

@author: kevin
"""

import pandas as pd
import random

df=pd.read_excel("Card_Price_Probability.xlsx", usecols="C,D,E,F,G,H,I,J,K")
df_clean = df.dropna()

price = df_clean["Price (CAD)"].tolist()

p1 = df_clean["P1"].tolist()
p2 = df_clean["P2"].tolist()
p3 = df_clean["P3"].tolist()
p4 = df_clean["P4"].tolist()
p5 = df_clean["P5"].tolist()
p6 = df_clean["P6"].tolist()


g = 0
sample = []
numTrials = 10
packsPerTrial = 8
packPrice = 38.94

while g < numTrials:
    cardsValue = 0
    i = 0
    while i < packsPerTrial:
        a=(sum(random.choices(price,weights=p1,k=4)))
        b=(sum(random.choices(price,weights=p2,k=3)))
        c=(sum(random.choices(price,weights=p3,k=1)))
        d=(sum(random.choices(price,weights=p4,k=1)))
        e=(sum(random.choices(price,weights=p5,k=1)))
        f=(sum(random.choices(price,weights=p6,k=1)))

        cardsValue += (a+b+c+d+e+f)
        ratio = cardsValue/(packPrice*packsPerTrial)
        i += 1

    sample.append(ratio)
    g += 1

#print(sample)
print(sample)
print(sum(sample)/numTrials)    

df_new = pd.DataFrame(sample, columns=['Processed Results'])
df_new.to_excel('Simulation_Results.xlsx', index=False)
