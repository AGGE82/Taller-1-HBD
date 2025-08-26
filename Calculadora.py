import math

class Calculadora:
    """
    Implementa una calculadora
    """

    tipo='cientifica'
    
    def __init__(self,operando1=0, operacion=None):
        self.operando1=operando1    
        self.operacion=operacion

    def __str__(self):
        if self.operacion is None:
            return str("Calculadora en espera")
        else:
            return str(self.operando1)
    
    def suma(self, operando2=None):
        self.operacion="+"
        try:
            self.operando1=self.operando1+operando2
        except Exception as err:
            print('Gestión de excepciones:', err)
            return "valor no definido"
    
    def resta(self, operando2=None):
        self.operacion="-"
        try:
            self.operando1=self.operando1-operando2
        except Exception as err:
            print('Gestión de excepciones:', err)
            return "valor no definido"
    
    def multiplicacion(self, operando2=None):
        self.operacion="*"
        try:
            self.operando1=self.operando1*operando2
        except Exception as err:
            print('Gestión de excepciones:', err)
            return "valor no definido"

    def potencia(self, potencia=None):
        self.operacion="^"
        try:
            self.operando1=self.operando1**potencia
        except Exception as err:
            print('Gestión de excepciones:', err)
            return "valor no definido"

    def raiz_cuadrada(self):
        self.operacion=" su raíz cuadrada es: "
        try:
            self.operando1=math.sqrt(self.operando1)
        except Exception as err:
            print('Gestión de excepciones:', err)
            return "valor no definido"
    
    def division(self, operando2=None):
        self.operacion="/"
        try:
            self.operando1=self.operando1/operando2
        except Exception as err:
            print('Gestión de excepciones:', err)
            return "valor no definido"

class Calculadora_Cientifica(Calculadora):
    def __init__(self,operando1=0,operacion=None):
        super().__init__(operando1,operacion)
    def seno(self):
        self.operacion="Sin ->"
        try:
            self.operando1=math.sin(self.operando1)
        except Exception as err:
            print('Gestión de excepciones:', err)
            return "valor no definido"
    def coseno(self):
        self.operacion="Cos ->"
        try:
            self.operando1=math.cos(self.operando1)
        except Exception as err:
            print('Gestión de excepciones:', err)
            return "valor no definido"
    def tangente(self):
        self.operacion="Tan ->"
        try:
            self.operando1=math.tan(self.operando1)
        except Exception as err:
            print('Gestión de excepciones:', err)
            return "valor no definido"
        