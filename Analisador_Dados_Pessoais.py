class Usuario:
    def __init__(self, nome, CPF):
        self.__nome = nome
        self.__CPF = CPF

    def get_nome_pub(self):
        return "Nome público:", self.__nome[0] + "+++"

    def get_CPF_mask(self):
        return "***.", self.__CPF[3:9], "-**"
    
user1 = Usuario('Bianca', '98732165412')
print(user1.get_nome_pub())
print(user1.get_CPF_mask())