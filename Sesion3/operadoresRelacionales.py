edad = 17

print ("¿soy mayor de edad?" , edad >= 18)
print ("¿soy menor de edad?" , edad < 18)
print ("¿tengo 17 años?" , edad == 17)
print ("¿tengo una edad diferente de 20", edad !=20)

######## ¿TENGO SALDO SUFICIENTE EN YAPE"

saldo = int (input ("ingrese saldo:"))
compra = int (input ("indique monto de la compra:"))

puedo_pagar = saldo >= compra
saldo_restante = saldo - compra 

print ("¿puedo pagarlo?" , puedo_pagar)
print ("saldo que quedaría", saldo_restante)