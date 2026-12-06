import math
def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    dir_mgn = math.sqrt(sum(x*x for x in direction))
    dir_unit_vec = [x/dir_mgn for x in direction]
    return sum(x*y for x,y in zip(arrow,dir_unit_vec)) 
