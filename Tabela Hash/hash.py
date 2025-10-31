# Converte o a string em um valor numérico
def funcao_hash(chave, tamanho): 
  return sum(ord(char) for char in chave) % tamanho;
# classe da tabela hash
class TabelaHash:
  def __init__(self,tamanho):
    self.size = tamanho
    self.table = [[] for _ in range(tamanho)]
  
  def setar_item(self, chave, valor):
    # calculamos o indice
    indice = funcao_hash(chave,self.size)
    # Verificamos se a chave já existe
    for par in self.table[indice]:
      if par[0] == chave:
        par[1] = valor
        return
    self.table[indice].append([chave, valor])
  
  def obter_item(self,chave):
    indice = funcao_hash(chave, self.size)
    for par in self.table[indice]:
      if par[0] == chave:
        return par[1]
    return None
  
  def remover_item(self, chave):
    indice = funcao_hash(chave, self.size)
    for par in self.table[indice]:
      if par[0] == chave:
        self.table[indice].remove(par)
        return
      
  def __repr__(self):
    return str(self.table)

tabela_hash = TabelaHash(10)
tabela_hash.setar_item("Bruno", 333)
tabela_hash.setar_item("Theo", 2323)
tabela_hash.setar_item("Josi", 23523)

print(tabela_hash)

print(tabela_hash.obter_item("Bruno"))

tabela_hash.remover_item("Bruno")
print(tabela_hash)
