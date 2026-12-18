from city_clothes import *
def heads(k,h,drop,fl,z):
    if k==HK:
        path('-21 -20L9 -24L23 -12L20 10L14 19L-3 17L-22 6Z',navy,4)
        path('-19 -12L5 -10L24 -14L19 -1L9 3L3 -2L-10 3L-18 -3Z',K,3)
        path('-10 -8L2 -6L0 -3L-6 -3Z M9 -6L21 -10L17 -4L12 -3Z',R if h else T)
        path('-20 -10L-26 -15L-21 -21L-27 -29L-14 -31L-18 -37L1 -32Q16 -32 22 -16L23 -11Z',rust,3.4)
        path('-26 -19L20 -23L25 -12L-22 -7Z',sun,3.1)
        path('-22 -26L-8 -29L12 -27L5 -25L-10 -24L-14 -21Z',Y)
        bars(-17,-16,-4,K)
        path('-14 4L0 0L18 3L22 11L10 21L-12 14Z',tin,3)
        el(8,11,9,K,2);bars(3,8,0,H)
        el(-16,2,6,V,2.5);el(-16,2,2,W)
    if k==CT:
        with grp(-13,-18,fl*.7):
            path('4 1L-13 -11L-4 -10Q-32 -33 -65 -19L-53 -17L-82 2L-66 -3L-73 10Q-52 -3 -38 3L-47 -1L-18 6L-6 5Z',plum,3.2)
            path('-60 -18L-23 -16L-8 -6L-42 -11L-31 -7L-71 0Z',mag)
            path('-55 -16L-42 -19L-26 -16L-42 -15Z',pink)
        path('-20 -14L0 -26L17 -15L21 1L13 16L2 19L-20 4Z',ice,3.8)
        path('-20 -8L3 -5L27 -14L20 -1L10 6L2 0L-13 4Z',K,2.9)
        path('6 -4L22 -10L12 0Z M-9 -5L-1 -3L0 0Z',mag if not h else G)
        path('-25 13L-27 -14L-34 -25L-17 -23L-23 -33L0 -25L26 -32L21 -21L34 -25L13 -10L-3 -12L9 -18L-9 -10L-11 3L-16 1L-14 19Z',G,3.5)
        path('-29 -22L-10 -20L-16 -26L-4 -20L18 -28L11 -20L26 -22L14 -15L10 -15L13 -19L-6 -15L-16 -9Z',ice)
        path('-20 -8L-10 -13L-19 1L-20 12Z M4 6L16 4L12 10Z',deep)
        with grp(-18,-3,-8):record(9,mag,W)
    if k==AN:
        path('-23 -14L12 -24L26 -8L25 9L19 17L-9 21L-23 6Z',A,3.7)
        path('-1 -13L18 -14L23 -4L22 8L10 13L4 5L10 3Z',E)
        path('-25 -2L-15 3L-14 -3L-4 5L4 4L15 8L21 5L27 0L30 14L22 11L22 22L13 21L5 34L-2 25L-10 27L-11 20L-26 18L-22 9L-32 7Z',rust,3.6)
        path('-20 4L-3 12L-6 7L8 15L20 11L12 21L5 29L5 19L-5 22L-3 17L-19 13Z',sun)
        path('0 4L13 7L21 5L17 12L8 13Z',W,2.2)
        line('8 10L12 8 M15 9L17 9',K,1.6)
        path('-16 -12L19 -15L27 -12L14 -3L8 -3L4 -8L-7 -5Z',K,2.2)
        path('10 -9L21 -13L16 -7Z M-5 -10L3 -10L2 -7Z',R if h else T)
        with grp(-4,1+drop*4,drop*17):
            path('-25 -7L-47 -34L-30 -31L-38 -46L-7 -40L5 -47L33 -31L22 -13L0 -9Z',navy,4)
            path('-35 -34L-8 -31L6 -39L25 -32L13 -23L-7 -27L-27 -21Z',tin)
            path('-26 -16L27 -27L43 -23L31 -15L0 -12L-18 -5Z',K,3)
            path('-25 -20L25 -30L26 -25L-21 -12Z',R,2.6)
            path('7 -17L37 -23L31 -19Z',Y)
            with grp(2,-28,-10,.63):anchor(T if not drop else G)
        if not drop:path('9 -10L24 -14L16 -6L11 -6Z',T if not h else R)
        el(-21,4,7,Y,2.7);el(-21,4,3,K)
    if k==TW:
        path('-22 -14L3 -24L20 -13L21 -4L24 3L19 6L14 17L6 19L-11 11L-22 -1Z',L,3.8)
        path('-18 -1L0 -5L5 5L14 14L7 17L-8 10Z',E)
        path('-8 -8L10 -5L23 -11L19 -1L9 2L5 -2L0 1L-8 -1Z',K,2)
        path('12 -5L21 -9L16 -3Z M-4 -5L3 -4L0 -2Z',ice if not h else mag)
        path('5 7L17 5L12 11L7 11Z',W,1.8)
        path('-26 14L-35 18L-31 4L-44 5L-28 -16Q-17 -38 15 -27L27 -33L24 -22L31 -24L20 -12L14 -16L1 -6L4 -16L-9 -9L-16 15L-22 8L-32 30Z',vi,3.6)
        path('-24 -14L-11 -25L-8 -18L-1 -26L20 -22L24 -26L22 -19L13 -19L5 -14L7 -21L-11 -16L-16 2L-18 -4L-25 1Z',lilac)
        path('-17 -23L-9 -30L-8 -21L-1 -27L1 -13L-4 -16L-11 -11Z',mag,2.4)
        with grp(-23,-8+drop*18,10+fl*.1):
            record(16,mag if not drop else S,ice)
            path('-20 -7L-35 -18L-30 -5L-39 -7L-23 5L-14 4Z',mag,3)
            line('-20 -9Q-34 3 -14 22',mag,3)
    if k==ZE:
        path('-25 -24L-3 -34L20 -27L26 -12L19 12L8 24L-7 18L-23 1Z',K,3.8)
        path('-18 -9L-29 -21L-33 -43L-11 -28L-14 -49L1 -36L21 -53L19 -32L35 -38L22 -19L7 -21L-3 -14L-3 -21L-17 -18Z',ice,3.9)
        path('-28 -35L-14 -24L-16 -28L-3 -23L-9 -37L1 -29L15 -46L12 -28L28 -34L22 -25L12 -26L-3 -19L-12 -22L-21 -18Z',G)
        path('-19 -13L-9 -9L-11 2L5 17L-7 14L-19 0Z M17 2L24 -10L20 5L8 18Z',M)
        if drop<.3:
            el(8,-3,11,ice if not h else G,1.5,13);el(8,-3,7,K,0,9)
            path('-10 10L26 -20L14 -4L17 -5L-6 13L-2 6Z',R,1.5)
        else:
            line('0 -13L8 -9L4 -2L15 2L12 10',G,2.7)
            path('-2 -13L6 -3L2 3L21 -14L16 -15L11 -5L7 -8Z',R if drop<1.3 else M)
        with grp(-19,-5,-20,.8):record(11,R if drop<.3 else K,W)
def disc(k,fl,h,drop):
    if k==TW:
        with grp(17,-23+drop*24,-30):
            record(17,vi if not drop else S,ice)
            path('6 -13L13 -20L16 -12L26 -15L14 1Z',vi,2.8)
    if k==ZE:
        with grp(-19,-9+min(drop,1)*18,fl*.34+drop*58,1 if drop<1.5 else .64):
            for i in range(3):
                with grp(a=i*120):
                    with grp(0,-min(1,drop)*7):
                        path('-50 -32A60 60 0 0 1 49 -34L36 -25A44 44 0 0 0 -37 -23Z',K,3.5)
                        path('-46 -35A58 58 0 0 1 46 -35L34 -30A48 48 0 0 0 -39 -28Z',R if drop<.25 else M)
                        path('-37 -40Q-22 -58 4 -56L-5 -52L-13 -52L-8 -54Z M28 -50L34 -47L25 -39Z',W)
                        path('-11 -58L-14 -45H0L5 -60Z',K)
                        line('-6 -57L-7 -50',W,2.5)
