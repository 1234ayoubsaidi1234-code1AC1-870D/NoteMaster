def valider_note(note):
    note = note.strip().upper()

    if note == "ABS":
        return None

    note = float(note.replace(",", "."))

    if note >= 0 and note <= 20:
        return note
    else:
        raise ValueError("Note hors limites (0 à 20).")
    
    
    
def valider_cef(cef):
    cef = cef.strip()

    if len(cef) == 10 and cef.isdigit():
        return cef
    else:
        raise ValueError("Le CEF doit contenir 10 chiffres.")
    
    
    
def saisir_valide(message, fonction_validation):
    while True:
        valeur = input(message)

        try:
            return fonction_validation(valeur)

        except ValueError as erreur:
            print(erreur)      
            
            
def valider_coef(coef):
    coef = int(coef)

    if coef >= 1 and coef <= 5:
        return coef
    else:
        raise ValueError("Le coefficient doit être entre 1 et 5.")   
    
    
    