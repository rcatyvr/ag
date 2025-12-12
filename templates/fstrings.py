#!/opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/bin/python3.14
# file: […]fstrings.py
""" Summary of fstrings.py
    This module contains general fstring formats that can be imported 
    into any other module. It is not a collection of examples, but rather 
    a collection of useful fstring formats that can be used in any 
    module.  """



import sys
sys.path.insert(0, "/Volumes/Shared/projects/developer/code/ag/")

# spacing with fstrings

def inset_r(r_in): return f'{'':>{r_in}}' # right inset

def inset_l(l_in): return f'{'':<{l_in}}' # left inset

def inset_c(c_in): return f'{'':^{c_in}}' # center inset

def dot_r(r_in): return f'{'':·>{r_in}}' # right dot inset

def dot_l(l_in): return f'{'':·<{l_in}}' # left dot inset

def dot_c(c_in): return f'{'':·^{c_in}}' # center dot inset
        

# fstring functions

    # reverse_str with the slice statement [::-1]
def reverseTxt(inTxt):
    print(inTxt[::-1])
       
    # rounding ƒ˜strings
decimal: float = 1_234.5678
percent: float =  0.5678

def decimal_in(decimal_places: float) -> str:
    return f'{decimal:,.{decimal_places}f}' 
decimal_2place = f'{decimal:,.2f}'


def percent_in(percent_places: float) -> str:
    return f'{percent:.{percent_places}%}'
percent_1place = f'{percent:.1%}'


""" New Lines
    """
dn1 = f'\n'
dn2 = f'\n\n'
dn3 = f'\n\n\n'
dn5 = f'\n\n\n\n\n'
dn10 = f'{dn5}{dn5}'  
dn20 = f'{dn10}{dn10}'
dn30 = f'{dn10}{dn20}'

    # line break
line_break = f'{dn2}{"_"*180}{dn2}'



""" ———————————————————————————————————————————————————————————————————————— """

def main() -> None:
    print(f'{dn3}This module contains general string formats that can be imported into any other module. {dn2} It is not a collection of examples, but rather collection of useful string formats that can be used in any module.{dn3}')

if __name__ == '__main__':
    main()
    print(line_break)    
    
    
    
    
    
    
 
    
    
""" These below are older style of fstring text spacers that are of fixed formats and do not use 
    passed parameters. I keep them for my own reference but do not use them anymore. """    

"""These spacers set the right-hand width of the spacer """
# r_in_set_1  = f'{'':>1}'
# r_in_set_2  = r_in_set_1+r_in_set_1
# r_in_set_3  = r_in_set_2+r_in_set_1
# r_in_set_4  = r_in_set_3+r_in_set_1
# r_in_set_5  = r_in_set_4+r_in_set_1
# r_in_set_6  = r_in_set_5+r_in_set_1
# r_in_set_7  = r_in_set_6+r_in_set_1
# r_in_set_8  = r_in_set_7+r_in_set_1
# r_in_set_9  = r_in_set_8+r_in_set_1
# r_in_set_10 = r_in_set_9+r_in_set_1
# r_in_set_20 = r_in_set_10+r_in_set_10
# r_in_set_30 = r_in_set_20+r_in_set_10
# r_in_set_40 = r_in_set_30+r_in_set_10
# r_in_set_50 = r_in_set_40+r_in_set_10

""" These spacers set the left-hand width of the spacer """
# l_in_set_1  = f'{'':<1}'
# l_in_set_2  = l_in_set_1+l_in_set_1
# l_in_set_3  = l_in_set_2+l_in_set_1
# l_in_set_4  = l_in_set_3+l_in_set_1
# l_in_set_5  = l_in_set_4+l_in_set_1
# l_in_set_6  = l_in_set_5+l_in_set_1
# l_in_set_7  = l_in_set_6+l_in_set_1
# l_in_set_8  = l_in_set_7+l_in_set_1
# l_in_set_9  = l_in_set_8+l_in_set_1
# l_in_set_10 = l_in_set_9+l_in_set_1
# l_in_set_20 = l_in_set_10+l_in_set_10
# l_in_set_30 = l_in_set_20+l_in_set_10
# l_in_set_40 = l_in_set_30+l_in_set_10
# l_in_set_50 = l_in_set_40+l_in_set_10

""" These spacers center from width of the spacer """
# c_in_set_1  = f'{'':^1}'
# c_in_set_2  = c_in_set_1+c_in_set_1
# c_in_set_3  = c_in_set_2+c_in_set_1
# c_in_set_4  = c_in_set_3+c_in_set_1
# c_in_set_5  = c_in_set_4+c_in_set_1
# c_in_set_6  = c_in_set_5+c_in_set_1
# c_in_set_7  = c_in_set_6+c_in_set_1
# c_in_set_8  = c_in_set_7+c_in_set_1
# c_in_set_9  = c_in_set_8+c_in_set_1
# c_in_set_10 = c_in_set_9+c_in_set_1
# c_in_set_20 = c_in_set_10+c_in_set_10
# c_in_set_30 = c_in_set_20+c_in_set_10
# c_in_set_40 = c_in_set_30+c_in_set_10
# c_in_set_50 = c_in_set_40+c_in_set_10


#         # leading_dots
""" These spacers add leading dots to the right-hand of the spacer """
# lead_dots2 = f'{'':·>2}'
# lead_dots3 = f'{'':·>3}'
# lead_dots4 = f'{'':·>4}'
# lead_dots6 = f'{'':·>6}'
