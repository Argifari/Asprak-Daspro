def KonversiSuhu(nilai,dari,ke):
  nilai = float(nilai)
  if dari == 'c':
    if ke == 'f':
      return CelciusToFahrenheit(nilai)
    elif ke == 'k':
      return CelciusToKelvin(nilai)
    else :
      return "input salah harus 'f' atau 'k'\n"
  elif dari == 'f':
    if ke == 'c':
      return FahrenheitToCelcius(nilai)
    elif ke == 'k':
      return FahrenheitToKelvin(nilai)
    else :
      return "input salah harus 'c'atau 'k'\n"
  elif dari == 'k':
    if ke == 'c':
      return KelvinToCelcius(nilai)
    elif ke == 'f':
      return KelvinToFahrenheit(nilai)
    else :
      return "input salah harus 'c' atau 'f' \n"
  else :
      return "input salah harus 'c', 'f', atau 'k'\n"


def CelciusToFahrenheit(C):
    return (C*(9/5)) + 32

def CelciusToKelvin(C):
    return C + 273.15

def FahrenheitToKelvin(F):
    return (F - 32)*5/9 + 273.15

def FahrenheitToCelcius(F):
  return (F - 32)*5/9

def KelvinToCelcius(K):
    return K - 273.15

def KelvinToFahrenheit(K):
    return (K - 273.15)*9/5 + 32

print(KonversiSuhu(20, 'c', 'f'))
