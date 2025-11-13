#!/usr/bin/env python3
"""
true_arabic.py - Encodeur/Décodeur pour alphabet arabe
أ=1, ب=2, ت=3, ..., ي=28
"""

def encoder_mot(mot):
    """
    Encode un mot arabe en séquence numérique
    أ=1, ب=2, ت=3, ..., ي=28
    """
    mot = mot.strip()
    resultat = []
    
    # Alphabet arabe complet (28 lettres)
    alphabet_arabe = {
        'أ': 1, 'ا': 1, 'إ': 1, 'آ': 1,  # Différentes formes de Alif
        'ب': 2, 'ت': 3, 'ث': 4, 'ج': 5, 'ح': 6, 'خ': 7,
        'د': 8, 'ذ': 9, 'ر': 10, 'ز': 11, 'س': 12, 'ش': 13,
        'ص': 14, 'ض': 15, 'ط': 16, 'ظ': 17, 'ع': 18, 'غ': 19,
        'ف': 20, 'ق': 21, 'ك': 22, 'ل': 23, 'م': 24, 'ن': 25,
        'ه': 26, 'و': 27, 'ي': 28, 'ء': 29, 'ة': 30, 'ى': 31, 'ئ': 32
    }
    
    for lettre in mot:
        if lettre in alphabet_arabe:
            numero = alphabet_arabe[lettre]
            resultat.append(str(numero))
        elif lettre.isalpha():
            # Si c'est une lettre latine, on l'encode aussi
            numero = ord(lettre.upper()) - ord('A') + 1
            resultat.append(str(numero))
    
    return '.'.join(resultat)

def decoder_sequence(sequence):
    """
    Décode une séquence numérique en mot arabe
    """
    nombres = sequence.split('.')
    mot_decode = []
    
    # Alphabet arabe inverse
    alphabet_inverse = {
        1: 'أ', 2: 'ب', 3: 'ت', 4: 'ث', 5: 'ج', 6: 'ح', 7: 'خ',
        8: 'د', 9: 'ذ', 10: 'ر', 11: 'ز', 12: 'س', 13: 'ش',
        14: 'ص', 15: 'ض', 16: 'ط', 17: 'ظ', 18: 'ع', 19: 'غ',
        20: 'ف', 21: 'ق', 22: 'ك', 23: 'ل', 24: 'م', 25: 'ن',
        26: 'ه', 27: 'و', 28: 'ي', 29: 'ء', 30: 'ة', 31: 'ى', 32: 'ئ'
    }
    
    for nombre in nombres:
        if nombre.isdigit():
            numero = int(nombre)
            if 1 <= numero <= 32:
                lettre = alphabet_inverse[numero]
                mot_decode.append(lettre)
            elif 1 <= numero <= 26:
                # Lettre latine
                lettre = chr(numero + ord('A') - 1)
                mot_decode.append(lettre)
    
    return ''.join(mot_decode)

def afficher_alphabet():
    """
    Affiche la table de correspondance alphabet arabe ↔ chiffres
    """
    print("\n" + "="*60)
    print("جدول المراسلات العربية (Arabic Correspondence Table)")
    print("="*60)
    
    alphabet = [
        ('أ', 1), ('ب', 2), ('ت', 3), ('ث', 4), ('ج', 5),
        ('ح', 6), ('خ', 7), ('د', 8), ('ذ', 9), ('ر', 10),
        ('ز', 11), ('س', 12), ('ش', 13), ('ص', 14), ('ض', 15),
        ('ط', 16), ('ظ', 17), ('ع', 18), ('غ', 19), ('ف', 20),
        ('ق', 21), ('ك', 22), ('ل', 23), ('م', 24), ('ن', 25),
        ('ه', 26), ('و', 27), ('ي', 28), ('ء', 29), ('ة', 30),
        ('ى', 31), ('ئ', 32)
    ]
    
    for i in range(0, len(alphabet), 4):
        ligne = alphabet[i:i+4]
        for lettre, num in ligne:
            print(f"{lettre}={num:2d}", end="  ")
        print()

def interface_terminal():
    """
    Interface interactive pour le terminal
    """
    print("=== مُشَفِّر/فَاكِه الأبجدية العربية ===")
    print("Arabic Alphabet Encoder/Decoder")
    print("أ=1, ب=2, ت=3, ..., ي=28")
    print("\nالأوامر (Commands):")
    print("  - أدخل كلمة عربية لتشفيرها (Enter Arabic word to encode)")
    print("  - أدخل تسلسلاً رقمياً (مثل 1.2.3) لفك تشفيره (Enter sequence to decode)")
    print("  - 'table' لعرض جدول المراسلات (show correspondence table)")
    print("  - 'quit' للخروج (to exit)")
    print("-" * 70)
    
    while True:
        try:
            entree = input("\nأدخل كلمة أو تسلسلاً : ").strip()
            
            if entree.lower() == 'quit':
                print("مع السلامة! (Goodbye!)")
                break
            elif entree.lower() == 'table':
                afficher_alphabet()
                continue
            
            if not entree:
                continue
            
            # Vérifier si l'entrée est une séquence numérique
            if '.' in entree and all(part.isdigit() for part in entree.split('.')):
                # C'est une séquence à décoder
                resultat = decoder_sequence(entree)
                print(f"🔓 تم فك التشفير (Decoded) : {resultat}")
            else:
                # C'est un texte à encoder
                resultat = encoder_mot(entree)
                print(f"🔒 تم التشفير (Encoded) : {resultat}")
                
        except KeyboardInterrupt:
            print("\n\nمع السلامة! (Goodbye!)")
            break
        except Exception as e:
            print(f"❌ خطأ (Error) : {e}")

# Exemples d'utilisation
if __name__ == "__main__":
    print("مُشَفِّر الأبجدية العربية - Arabic Alphabet Encoder")
    print("أ=1, ب=2, ت=3, ..., ي=28\n")
    
    # Exemples démonstratifs
    print("أمثلة (Examples):")
    print(f"  'سلام' → {encoder_mot('سلام')}")
    print(f"  '12.23.1.24' → {decoder_sequence('12.23.1.24')}")
    print(f"  'شكراً' → {encoder_mot('شكراً')}")
    
    interface_terminal()
