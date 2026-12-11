python = {"Ana","Bruno","Carlos","Daniel"}
ia = {"Carlos","Daniel","Eduardo","Fernanda"}
web = {"Ana","Carlos","Gabriel","Helena"}

#Quem participou de pelo menos um dos minicursos
#print(python | ia | web)
#print(python.union(ia).union(web))

#Quem participou dos três minicursos
#print(python & ia & web)
#print(python.intersection(ia).intersection(web))

#Quem participou somente do curso web
#print(web - python - ia)
#print(web.difference(python).difference(ia))

#Quantas pessoas participaram dos cursos
print(len(python | ia | web))