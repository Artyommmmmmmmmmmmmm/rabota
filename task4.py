def task4(h, m):
    ref_h = 0
    ref_m = 0
    hours = list(range(12))
    minutes = list(range(60))
    # print(minutes)

    if m > 30:
        ref_m = minutes[(m + (30-m)*2)]
    elif m < 30:
        ref_m = minutes[(m - m*2)]
    elif m == 30:
        ref_m = minutes[30]

    if h > 6:
        ref_h = hours[h + (6-h)*2]
    elif h < 6:
        ref_h = hours[h - h*2]
    elif h == 6:
        ref_h = hours[6]
    print(ref_h, ref_m)

task4(12, 60)