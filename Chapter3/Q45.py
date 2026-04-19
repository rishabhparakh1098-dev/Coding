characteristic=input("Enter the characteristic of the wave measurement (Wavelength or Frequency): ")
if characteristic=="Wavelength":
    wavelength=float(input("Enter the wavelength of the wave (in m) : "))
    if  wavelength>(10**(-1)):
        wave_type="Radio Waves"
    elif (10**(-1))>=wavelength>(10**(-3)):
        wave_type="Microwaves"
    elif (10**(-3))>=wavelength>(7*(10**(-7))):
        wave_type="Infrared"
    elif (7*(10**(-7)))>=wavelength>=(4*(10**(-7))):
        wave_type="Visible Light"
    elif (4*(10**(-7)))>wavelength>=(10**(-8)):
        wave_type="Ultraviolet"
    elif (10**(-8))>wavelength>=(10**(-11)):
        wave_type="X-Rays"
    elif wavelength<(10**(-11)):
        wave_type="Gamma Rays"
elif characteristic=="Frequency":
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