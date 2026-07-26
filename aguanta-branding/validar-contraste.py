def srgb_to_lin(c):
    c = c/255.0
    return c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4
def lum(hexs):
    h = hexs.lstrip('#')
    return (0.2126*srgb_to_lin(int(h[0:2],16))
           +0.7152*srgb_to_lin(int(h[2:4],16))
           +0.0722*srgb_to_lin(int(h[4:6],16)))
def ratio(a,b):
    la,lb = lum(a),lum(b); hi,lo = max(la,lb),min(la,lb)
    return (hi+0.05)/(lo+0.05)

print("=== CANDIDATOS OXIDO (reemplazo de terracota generica) ===")
for c in ['#C1502E','#A8402A','#9C3D24','#93381F','#8A3520']:
    print(f"{c}  vs Blanco {ratio(c,'#FFFFFF'):5.2f} | vs Negro {ratio(c,'#231F20'):5.2f} | "
          f"vs Amarillo {ratio(c,'#FFEE00'):5.2f} | vs Arena {ratio(c,'#E2DFD5'):5.2f}")

print()
print("=== PALETA FINAL PROPUESTA ===")
P = {
 'Amarillo Cochez':'#FFEE00','Negro Cochez':'#231F20','Blanco':'#FFFFFF',
 'Oxido':'#9C3D24','Patina':'#3A5750','Plano':'#2E4A6B',
 'Cal':'#E2DFD5','Grafito':'#494A46',
}
GROUNDS = ['Negro Cochez','Blanco','Oxido','Patina','Plano','Cal','Amarillo Cochez']
INKS    = ['Blanco','Negro Cochez','Amarillo Cochez','Cal','Grafito']
print(f"{'FONDO':<18}" + ''.join(f"{i:>17}" for i in INKS))
print('-'*103)
for g in GROUNDS:
    row = f"{g:<18}"
    for i in INKS:
        if i==g: row += f"{'—':>17}"; continue
        r = ratio(P[g],P[i])
        tag = 'AA' if r>=4.5 else ('lg' if r>=3.0 else 'no')
        row += f"{f'{r:.2f} {tag}':>17}"
    print(row)
