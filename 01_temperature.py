#!/usr/bin/env python3
# -*- coding: utf-8 -*-
s = input("请输入温度（如 25C 或 77F）：").strip().upper()
try:
    if s[-1]=='C':
        s1=float(s[:-1])
        s2=s1*1.8+32
        print(f'{s1:.1f}℃ = {s2:.1f}℉')
    elif s[-1]=='F':
        s1=float(s[:-1])
        s2=(s1-32)/1.8
        print(f'{s1:.1f}℉ = {s2:.1f}℃')
    else: 
        print('格式不对，请写 25C 或 77F')
except ValueError:
    print('格式不对，请写 25C 或 77F')