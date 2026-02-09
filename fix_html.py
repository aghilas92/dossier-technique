#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Lire le fichier
with open(r'c:\git\dossier-technique\index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Trouver et corriger les lignes 743-744
output_lines = []
i = 0
while i < len(lines):
    line = lines[i]
    
    # Si on trouve la ligne avec le HTML échappé mal formé
    if '\\r\\n <div class=\\"form-group' in line:
        # Remplacer par la bonne version
        output_lines.append('                    </div>\r\n')
        output_lines.append('                    <div class="form-group">\r\n')
        output_lines.append('                        <label for="phone">Téléphone</label>\r\n')
        output_lines.append('                        <input type="tel" id="phone" name="phone" placeholder="07 12 34 56 78">\r\n')
        output_lines.append('                    </div>\r\n')
        # Sauter la ligne mal formée suivante aussi
        i += 2
    else:
        output_lines.append(line)
        i += 1

# Écrire le fichier corrigé
with open(r'c:\git\dossier-technique\index.html', 'w', encoding='utf-8') as f:
    f.writelines(output_lines)

print("HTML corrigé avec succès!")
