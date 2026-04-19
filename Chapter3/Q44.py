frequency=float(input("Enter the frequency of the wave (in Hz) : "))
if frequency<(3*(10**(9))):
    wave_type="Radio Waves"
elif (3*(10**(9)))<=frequency<(3*(10**(11))):
    wave_type="Microwaves"
elif (3*(10**(11)))<=frequency<(4*(10**(14))):
    wave_type="Infrared"
elif (4*(10**(14)))<=frequency<=(7.5*(10**(14))):
    wave_type="Visible Light"
elif (7.5*(10**(14)))<frequency<=(3*(10**(16))):
    wave_type="Ultraviolet"
elif (3*(10**(16)))<frequency<=(3*(10**(19))):
    wave_type="X-Rays"
elif frequency>(3*(10**(19))):
    wave_type="Gamma Rays"
print("The waves are ",wave_type,".",sep="")