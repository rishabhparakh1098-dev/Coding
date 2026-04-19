from math import log
unit=input("Enter unit of measurement for sound level (dB or Pa): ")
if unit=="Pa":
    pressure=float(input("Enter the value of sound pressure (in Pa): "))
    loudness=(20*log((pressure/(20*(10**(-6)))),10))
elif unit=="dB":
    loudness=float(input("Enter the value for sound level (in dB): "))
if loudness>=130:
    print("Threshold of pain")
elif 120<=loudness<130:
    print("Possible hearing damage")
elif 100<=loudness<120:
    print("Jack hammer at 1 m")
elif 90<=loudness<100:
    print("Traffic on a busy roadway at 10 m")
elif 60<=loudness<90:
    print("Normal conversation")
elif 30<=loudness<60:
    print("Calm library")
elif 0<=loudness<30:
    print("Light leaf rustling")