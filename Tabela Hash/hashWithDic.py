tabelaHash = {}
tabelaHash["Bruno"] = 332;
tabelaHash["Theo"] = 123;
tabelaHash["Bruce"] = 567;

print(tabelaHash);

print("Telefone: ", tabelaHash["Bruno"])
print("Telefone: ", tabelaHash["Bruce"])

del(tabelaHash["Bruno"])
print(tabelaHash)