#Danya Natalie Lopez De la Torre - 250254
#Votaciones de candidatos en una elección de grupo
print("Bienvenido al sistema de votaciones.")
print("Los participantes en estas votaciones son Hugo, Paco y Luis, en los puestos de .")
print("En los puestos de Jefe de grupo y Tesorero, con primero y segundo lugar respectivamente.")
#Votos de los candidatos, inicializados a cero
votantes = 0
Hugo = 0
Paco = 0
Luis = 0
while votantes<15:
    votantes += 1
    print(f"\nVotante {votantes}:")
    # Solicitar el nombre del candidato
    voto = input("Ingrese el nombre del candidato (Hugo, Paco, Luis): ").strip().capitalize()
    if voto == "Hugo":
        Hugo += 1
    elif voto == "Paco":
        Paco += 1
    elif voto == "Luis":
        Luis += 1
    else:
        try:
            raise ValueError("Candidato no válido. Por favor, ingrese Hugo, Paco o Luis.")
        except ValueError as e:
            print(e)
            votantes -= 1  # No contar este voto

#Porcentaje de votos
p_Hugo = (Hugo / votantes) * 100
p_Paco = (Paco / votantes) * 100
p_Luis = (Luis / votantes) * 100
# Mostrar los resultados de la votación
print("\n-- Resultados de la votación --")
if Hugo>Paco and Paco>Luis:
    print(f"Hugo es el candidato Ganador a Jefe de grupo con {Hugo} votos representando el {p_Hugo}%.")
    print(f"Paco es el candidato ganador a Tesorero con {Paco} votos representando el {p_Paco}%.")
    print(f"Gracias a Luis por participar con {Luis} votos representando el {p_Luis}%.")
elif Paco>Hugo and Hugo>Luis:
    print(f"Paco es el candidato Ganador a Jefe de grupo con {Paco} votos representando el {p_Paco}%.")
    print(f"Hugo es el candidato ganador a Tesorero con {Hugo} votos representando el {p_Hugo}%.")
    print(f"Gracias a Luis por participar con {Luis} votos representando el {p_Luis}%.")
elif Luis>Hugo and Hugo>Paco:
    print(f"Luis es el candidato Ganador a Jefe de grupo con {Luis} votos representando el {p_Luis}%.")
    print(f"Hugo es el candidato ganador a Tesorero con {Hugo} votos representando el {p_Hugo}%.")
    print(f"Gracias a Paco por participar con {Paco} votos representando el {p_Paco}%.")
elif Hugo>Paco and Luis>Paco:
    print(f"Hugo es el candidato Ganador a Jefe de grupo con {Hugo} votos representando el {p_Hugo}%.")
    print(f"Luis es el candidato ganador a Tesorero con {Luis} votos representando el {p_Luis}%.")
    print(f"Gracias a Paco por participar con {Paco} votos representando el {p_Paco}%.")
elif Paco>Hugo and Luis>Hugo:
    print(f"Paco es el candidato Ganador a Jefe de grupo con {Paco} votos representando el {p_Paco}%.")
    print(f"Luis es el candidato ganador a Tesorero con {Luis} votos representando el {p_Luis}%.")
    print(f"Gracias a Hugo por participar con {Hugo} votos representando el {p_Hugo}%.")
elif Luis>Paco and Paco>Hugo:
    print(f"Luis es el candidato Ganador a Jefe de grupo con {Luis} votos representando el {p_Luis}%.")
    print(f"Paco es el candidato ganador a Tesorero con {Paco} votos representando el {p_Paco}%.")
    print(f"Gracias a Hugo por participar con {Hugo} votos representando el {p_Hugo}%.")
elif Hugo == Paco and Hugo > Luis:
    print(f"Hugo y Paco son los candidatos Ganadores a Jefe de grupo con {Hugo} votos representando el {p_Hugo}%.")
    print(f"Luis es el candidato ganador a Tesorero con {Luis} votos representando el {p_Luis}%.")
    print("Repitan la votación para elegir entre Hugo y Paco.")
    # Reiniciar votos para desempate
    desempate_Hugo = 0
    desempate_Paco = 0
    votos_validos = 0
    while votos_validos < 15:
        voto = input("Ingrese el nombre del candidato (Hugo, Paco): ").strip().capitalize()
        if voto == "Hugo":
            desempate_Hugo += 1
            votos_validos += 1
        elif voto == "Paco":
            desempate_Paco += 1
            votos_validos += 1
        else:
            print("Candidato no válido. Voto invalido.")
    if desempate_Hugo > desempate_Paco:
        print(f"Hugo es el candidato Ganador a Jefe de grupo con {desempate_Hugo} votos.")
        print(f"Paco es el candidato ganador a Tesorero con {desempate_Paco} votos.")
    elif desempate_Paco > desempate_Hugo:
        print(f"Paco es el candidato Ganador a Jefe de grupo con {desempate_Paco} votos.")
        print(f"Hugo es el candidato ganador a Tesorero con {desempate_Hugo} votos.")
    else:
        print("Empate nuevamente entre Hugo y Paco. Repita la votación.")
elif Hugo == Luis and Hugo > Paco:
    print(f"Hugo y Luis son los candidatos Ganadores a Jefe de grupo con {Hugo} votos representando el {p_Hugo}%.")
    print(f"Paco es el candidato ganador a Tesorero con {Paco} votos representando el {p_Paco}%.")
    print("Repitan la votación para elegir entre Hugo y Luis.")
    # Reiniciar votos para desempate entre Hugo y Luis
    desempate_Hugo = 0
    desempate_Luis = 0
    votos_validos = 0
    while votos_validos < 15:
        voto = input("Ingrese el nombre del candidato (Hugo, Luis): ").strip().capitalize()
        if voto == "Hugo":
            desempate_Hugo += 1
            votos_validos += 1
        elif voto == "Luis":
            desempate_Luis += 1
            votos_validos += 1
        else:
            print("Candidato no válido. Voto invalido")
    if votos_validos > 0:
        p_desempate_Hugo = (desempate_Hugo / votos_validos) * 100
        p_desempate_Luis = (desempate_Luis / votos_validos) * 100
    else:
        p_desempate_Hugo = 0
        p_desempate_Luis = 0
    if desempate_Hugo > desempate_Luis:
        print(f"Hugo es el candidato Ganador a Jefe de grupo con {desempate_Hugo} votos representando el {p_desempate_Hugo}%.")
        print(f"Luis es el candidato ganador a Tesorero con {desempate_Luis} votos representando el {p_desempate_Luis}%.")
    elif desempate_Luis > desempate_Hugo:
        print(f"Luis es el candidato Ganador a Jefe de grupo con {desempate_Luis} votos representando el {p_desempate_Luis}%.")
        print(f"Hugo es el candidato ganador a Tesorero con {desempate_Hugo} votos representando el {p_desempate_Hugo}%.")
    else:
        print("Empate nuevamente entre Hugo y Luis. Repita la votación.")
elif Paco == Luis and Paco > Hugo:
    print(f"Paco y Luis son los candidatos Ganadores a Jefe de grupo con {Paco} votos representando el {p_Paco}%.")
    print(f"Hugo es el candidato ganador a Tesorero con {Hugo} votos representando el {p_Hugo}%.")
    print("Repitan la votación para elegir entre Paco y Luis.")
    # Reiniciar votos para desempate entre Paco y Luis
    desempate_Paco = 0
    desempate_Luis = 0
    votos_validos = 0
    while votos_validos < 15:
        voto = input("Ingrese el nombre del candidato (Paco, Luis): ").strip().capitalize()
        if voto == "Paco":
            desempate_Paco += 1
            votos_validos += 1
        elif voto == "Luis":
            desempate_Luis += 1
            votos_validos += 1
        else:
            print("Candidato no válido. Voto invalido")
    if votos_validos > 0:
        p_desempate_Paco = (desempate_Paco / votos_validos) * 100
        p_desempate_Luis = (desempate_Luis / votos_validos) * 100
    else:
        p_desempate_Paco = 0
        p_desempate_Luis = 0
    if desempate_Paco > desempate_Luis:
        print(f"Paco es el candidato Ganador a Jefe de grupo con {desempate_Paco} votos representando el {p_desempate_Paco}%.")
        print(f"Luis es el candidato ganador a Tesorero con {desempate_Luis} votos representando el {p_desempate_Luis}%.")
    elif desempate_Luis > desempate_Paco:
        print(f"Luis es el candidato Ganador a Jefe de grupo con {desempate_Luis} votos representando el {p_desempate_Luis}%.")
        print(f"Paco es el candidato ganador a Tesorero con {desempate_Paco} votos representando el {p_desempate_Paco}%.")
    else:
        print("Empate nuevamente entre Paco y Luis. Repita la votación.")
else:
    print("Todos los candidatos tienen el mismo número de votos. Por favor, repita la votación.")
print("\nGracias por participar en las votaciones.")

    
