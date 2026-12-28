"""Check axis-aligned 2-D enclosure for contacts and vias."""
def enclosed(inner,outer,minimum_nm=0.0):
    if minimum_nm<0: raise ValueError("minimum_nm must be nonnegative")
    ix1,iy1,ix2,iy2=map(float,inner); ox1,oy1,ox2,oy2=map(float,outer)
    if ix2<=ix1 or iy2<=iy1 or ox2<=ox1 or oy2<=oy1: raise ValueError("rectangles must have positive area")
    margins=(ix1-ox1,iy1-oy1,ox2-ix2,oy2-iy2)
    return {"passed":min(margins)>=minimum_nm,"margins_nm":list(margins),"minimum_nm":minimum_nm}

def check_contact(contact,active,minimum_nm=0.0): return enclosed(contact,active,minimum_nm)
def check_via(via,lower_metal,upper_metal,minimum_nm=0.0):
    lo=enclosed(via,lower_metal,minimum_nm); hi=enclosed(via,upper_metal,minimum_nm)
    return {"passed":lo["passed"] and hi["passed"],"lower":lo,"upper":hi}
