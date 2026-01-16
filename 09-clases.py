class OperaBass:
    # Declaracion de propiedades
    num1 = 0
    um2 = 0
    res = 0
    
    #Declaracion de constructor
    def __init__(self):
        self.num1=0
        self.um2=0
    
    #Cade metodo lleva la palabra reservada self
    def suma(self):
        self.res=self.num1+self.um2
        print("La suma es: {}".format(self.res))
    
    def resta(self):
        self.res=self.num1-self.um2
        print("La resta es: {}".format(self.res))

def main():
    obj = OperaBass()
    obj.suma()

if __name__ == "__main__":
    main()