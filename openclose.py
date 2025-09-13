def calc_area(shape):

    if shape['type']=='Circle':
        print("area of circle :")
        return 3.14 *shape['radius']*shape['radius']
    
    elif shape['type']=='rectangle':
        print("area of rect:")
        return shape['length']*shape['width']
    else:
        print("not a shape")

Circle={'type':'Circle','radius':4}
rectangle={'type':'rectangle','length':4,'width':5}

print(calc_area(Circle))
print(calc_area(rectangle))