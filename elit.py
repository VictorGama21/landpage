from graphviz import Digraph

# Criar diagrama em formato mapa mental
dot = Digraph(comment="Mapa Mental - Engenharia de Requisitos", format="png")

# Nó central
dot.node("ER", "Engenharia de Requisitos", shape="oval", style="filled", color="lightblue")

# Ramos principais
dot.node("R", "Requisito\n(Funcional / Não Funcional)", shape="box", color="lightgreen")
dot.node("E", "Elicitação\n(Como coletar)", shape="box", color="lightyellow")
dot.node("T", "Tratamento\n(Documentar, Validar, Negociar, Priorizar)", shape="box", color="lightpink")
dot.node("F", "Fontes de Requisitos", shape="box", color="lightgrey")
dot.node("C", "Comunicação em Grupo", shape="box", color="lightcoral")

# Conexões
dot.edges([("ER", "R"), ("ER", "E"), ("ER", "T"), ("ER", "F"), ("ER", "C")])

# Sub-ramos de Elicitação
dot.node("Ent", "Entrevistas")
dot.node("Q", "Questionários")
dot.node("W", "Workshops / Reuniões")
dot.node("B", "Brainstorming")
dot.node("O", "Observação")
dot.node("P", "Protótipos")
dot.edges([("E", "Ent"), ("E", "Q"), ("E", "W"), ("E", "B"), ("E", "O"), ("E", "P")])

# Sub-ramos de Fontes
dot.node("S", "Stakeholders")
dot.node("SE", "Sistemas Existentes")
dot.node("N", "Normas / Leis")
dot.node("Esp", "Especialistas")
dot.edges([("F", "S"), ("F", "SE"), ("F", "N"), ("F", "Esp")])

# Sub-ramos de Comunicação
dot.node("Livre", "Discussão Livre")
dot.node("Ordem", "Um por vez falar")
dot.edges([("C", "Livre"), ("C", "Ordem")])

# Renderizar
output_path = "/mnt/data/mapa_mental_requisitos"
dot.render(output_path, cleanup=True)

output_path + ".png"
