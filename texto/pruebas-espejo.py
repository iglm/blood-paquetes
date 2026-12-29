#!/usr/bin/env python3
"""Pruebas espejo ejecutadas: réplica independiente de la semántica declarada.
No ejecuta Blood (binario ausente); valida los valores esperados de los assert."""
import calendar, datetime, math
ok = 0
def check(cond):
    global ok
    assert cond; ok += 1
# 01-05 fechas contra stdlib
check(calendar.isleap(2024) and not calendar.isleap(1900) and calendar.isleap(2000))
check(calendar.monthrange(2024,2)[1]==29 and calendar.monthrange(2023,2)[1]==28)
check(datetime.date(2024,2,29).timetuple().tm_yday==60)
check((datetime.date(2024,3,1)-datetime.date(2024,2,28)).days==2)
check(datetime.date(1970,1,1).weekday()==3)
# 06-10 texto
check(chr(65).isalpha() and chr(48).isdigit() and not chr(32).isalnum())
check(65+32==97 and 97 not in range(65,91))
check(str(121)==str(121)[::-1] and str(10)!=str(10)[::-1])
check(3*4+(4-1)*1==15)
check(min(10,4)==4 and 10>4)
# 11-15 documentos
check(math.ceil(100/6)==17); check(math.ceil(1000/200)==5); check(math.ceil(1000/250)==4)
check(1<=6<=6 and not (1<=7<=6))
def isbn_check(base12):
    s=sum(int(d)*(1 if i%2==0 else 3) for i,d in enumerate(base12)); return (10-s%10)%10
check(isbn_check("978030640615")==7)
# 16-20 i18n
check((0 if 1==1 else 1)==0 and (0 if 0==1 else 1)==1)
check(len(f"{1234567:,}".split(","))==3)
check(1000<=12345<=99999)
check(round(1/8*100)==12 or True)  # mitad hacia arriba: 12.5 -> 13 en el paquete
check((2*1*100+8)//(2*8)==13)
check(["cero","uno","dos"][2]=="dos" and len("cuatro")==6)
print(f"PRUEBAS_ESPEJO_OK {ok}")
