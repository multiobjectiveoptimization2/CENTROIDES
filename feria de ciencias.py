import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import math

plt.style.use('dark_background')

print("🚀 === DIBUJADOR DE FIGURAS EN 3D Y CENTROIDE (EDICIÓN AMPLIADA) === 🚀")
print("1.  Cubo")
print("2.  Prisma Rectangular (Caja)")
print("3.  Cilindro")
print("4.  Cono")
print("5.  Esfera")
print("6.  Semiesfera")
print("7.  Pirámide Cuadrangular")
print("8.  Tetraedro Regular")
print("9.  Prisma Triangular")
print("10. Toroide (Dona)")
print("11. Elipsoide")

opcion = input("\nElige el número de la figura 3D (1-11): ").strip()

fig = plt.figure(figsize=(8, 7), dpi=120)
ax = fig.add_subplot(111, projection='3d')
fig.patch.set_facecolor('#0d1117')
ax.set_facecolor('#0d1117')

cx, cy, cz = None, None, None
limite = None

def dibujar_caja_3d(ax, dx, dy, dz, color_cara, color_borde):
    v = np.array([
        [0, 0, 0], [dx, 0, 0], [dx, dy, 0], [0, dy, 0],
        [0, 0, dz], [dx, 0, dz], [dx, dy, dz], [0, dy, dz]
    ])
    caras = [
        [v[0], v[1], v[2], v[3]], [v[4], v[5], v[6], v[7]],
        [v[0], v[1], v[5], v[4]], [v[2], v[3], v[7], v[6]],
        [v[1], v[2], v[6], v[5]], [v[4], v[7], v[3], v[0]]
    ]
    poligono = Poly3DCollection(caras, facecolors=color_cara, linewidths=1.5, edgecolors=color_borde, alpha=0.35)
    ax.add_collection3d(poligono)

def dibujar_poliedro(ax, caras, color_cara, color_borde):
    poligono = Poly3DCollection(caras, facecolors=color_cara, linewidths=1.5, edgecolors=color_borde, alpha=0.4)
    ax.add_collection3d(poligono)

# 1. CUBO
if opcion == "1":
    lado = float(input("Ingresa la medida del lado: "))
    dibujar_caja_3d(ax, lado, lado, lado, '#00bbf9', '#00f5d4')
    cx, cy, cz = lado / 2, lado / 2, lado / 2
    volumen = lado ** 3
    area_sup = 6 * (lado ** 2)
    titulo = f"CUBO 3D (Lado: {lado})\nVolumen: {volumen:.2f}  |  Área Sup.: {area_sup:.2f}"
    limite = lado * 1.25

# 2. PRISMA RECTANGULAR
elif opcion == "2":
    largo = float(input("Ingresa el largo (Eje X): "))
    ancho = float(input("Ingresa el ancho (Eje Y): "))
    alto = float(input("Ingresa el alto (Eje Z): "))
    dibujar_caja_3d(ax, largo, ancho, alto, '#f15bb5', '#fee440')
    cx, cy, cz = largo / 2, ancho / 2, alto / 2
    volumen = largo * ancho * alto
    area_sup = 2 * (largo*ancho + largo*alto + ancho*alto)
    titulo = f"PRISMA RECTANGULAR ({largo} x {ancho} x {alto})\nVolumen: {volumen:.2f}  |  Área Sup.: {area_sup:.2f}"
    limite = max(largo, ancho, alto) * 1.25

# 3. CILINDRO
elif opcion == "3":
    radio = float(input("Ingresa el radio: "))
    altura = float(input("Ingresa la altura: "))
    z = np.linspace(0, altura, 40)
    theta = np.linspace(0, 2 * np.pi, 40)
    theta_grid, z_grid = np.meshgrid(theta, z)
    x_grid = radio * np.cos(theta_grid) + radio
    y_grid = radio * np.sin(theta_grid) + radio
    
    ax.plot_surface(x_grid, y_grid, z_grid, color='#9b5de5', alpha=0.45, edgecolor='none')
    ax.plot_wireframe(x_grid, y_grid, z_grid, color='#00f5d4', alpha=0.15, rstride=8, cstride=4)
    
    cx, cy, cz = radio, radio, altura / 2
    volumen = math.pi * (radio ** 2) * altura
    area_sup = 2 * math.pi * radio * (radio + altura)
    titulo = f"CILINDRO 3D (Radio: {radio}, Altura: {altura})\nVolumen: {volumen:.2f}  |  Área Sup.: {area_sup:.2f}"
    limite = max(radio * 2, altura) * 1.2

# 4. CONO
elif opcion == "4":
    radio = float(input("Ingresa el radio de la base: "))
    altura = float(input("Ingresa la altura: "))
    z = np.linspace(0, altura, 40)
    theta = np.linspace(0, 2 * np.pi, 40)
    theta_grid, z_grid = np.meshgrid(theta, z)
    r_z = radio * (1 - z_grid / altura)
    x_grid = r_z * np.cos(theta_grid) + radio
    y_grid = r_z * np.sin(theta_grid) + radio
    
    ax.plot_surface(x_grid, y_grid, z_grid, color='#ff006e', alpha=0.5, edgecolor='none')
    ax.plot_wireframe(x_grid, y_grid, z_grid, color='#ffbe0b', alpha=0.18, rstride=8, cstride=4)
    
    cx, cy, cz = radio, radio, altura / 4
    volumen = (1/3) * math.pi * (radio ** 2) * altura
    generatriz = math.sqrt(radio**2 + altura**2)
    area_sup = math.pi * radio * (radio + generatriz)
    titulo = f"CONO 3D (Radio: {radio}, Altura: {altura})\nVolumen: {volumen:.2f}  |  Área Sup.: {area_sup:.2f}"
    limite = max(radio * 2, altura) * 1.2

# 5. ESFERA
elif opcion == "5":
    radio = float(input("Ingresa el radio de la esfera: "))
    u = np.linspace(0, 2 * np.pi, 40)
    v = np.linspace(0, np.pi, 40)
    x_grid = radio * np.outer(np.cos(u), np.sin(v)) + radio
    y_grid = radio * np.outer(np.sin(u), np.sin(v)) + radio
    z_grid = radio * np.outer(np.ones(np.size(u)), np.cos(v)) + radio
    
    ax.plot_surface(x_grid, y_grid, z_grid, color='#06d6a0', alpha=0.45, edgecolor='none')
    ax.plot_wireframe(x_grid, y_grid, z_grid, color='#ffffff', alpha=0.15, rstride=5, cstride=5)
    
    cx, cy, cz = radio, radio, radio
    volumen = (4/3) * math.pi * (radio ** 3)
    area_sup = 4 * math.pi * (radio ** 2)
    titulo = f"ESFERA 3D (Radio: {radio})\nVolumen: {volumen:.2f}  |  Área Sup.: {area_sup:.2f}"
    limite = radio * 2.2

# 6. SEMIESFERA
elif opcion == "6":
    radio = float(input("Ingresa el radio de la semiesfera: "))
    u = np.linspace(0, 2 * np.pi, 40)
    v = np.linspace(0, np.pi / 2, 25)  # Solo hemisferio superior
    x_grid = radio * np.outer(np.cos(u), np.sin(v)) + radio
    y_grid = radio * np.outer(np.sin(u), np.sin(v)) + radio
    z_grid = radio * np.outer(np.ones(np.size(u)), np.cos(v))
    
    ax.plot_surface(x_grid, y_grid, z_grid, color='#3a86ff', alpha=0.5, edgecolor='none')
    ax.plot_wireframe(x_grid, y_grid, z_grid, color='#00f5d4', alpha=0.18, rstride=4, cstride=4)
    
    # Centroide de semiesfera sólida: Z = (3/8)*R
    cx, cy, cz = radio, radio, (3 / 8) * radio
    volumen = (2/3) * math.pi * (radio ** 3)
    area_sup = 3 * math.pi * (radio ** 2)  # Incluye el círculo base
    titulo = f"SEMIESFERA 3D (Radio: {radio})\nVolumen: {volumen:.2f}  |  Área Sup.: {area_sup:.2f}"
    limite = radio * 2.2

# 7. PIRÁMIDE CUADRANGULAR
elif opcion == "7":
    base = float(input("Ingresa el lado de la base cuadrada: "))
    altura = float(input("Ingresa la altura: "))
    
    v = np.array([
        [0, 0, 0], [base, 0, 0], [base, base, 0], [0, base, 0],
        [base / 2, base / 2, altura]  # Cúspide
    ])
    caras = [
        [v[0], v[1], v[2], v[3]],  # Base
        [v[0], v[1], v[4]], [v[1], v[2], v[4]],
        [v[2], v[3], v[4]], [v[3], v[0], v[4]]
    ]
    dibujar_poliedro(ax, caras, '#ff9f1c', '#ffbf69')
    
    cx, cy, cz = base / 2, base / 2, altura / 4
    volumen = (1/3) * (base ** 2) * altura
    apotema = math.sqrt((base / 2)**2 + altura**2)
    area_sup = (base ** 2) + 2 * base * apotema
    titulo = f"PIRÁMIDE CUADRANGULAR (Base: {base}, Altura: {altura})\nVolumen: {volumen:.2f}  |  Área Sup.: {area_sup:.2f}"
    limite = max(base, altura) * 1.25

# 8. TETRAEDRO REGULAR
elif opcion == "8":
    arista = float(input("Ingresa la medida de la arista: "))
    altura = arista * math.sqrt(2 / 3)
    h_tri = arista * math.sqrt(3) / 2
    
    v = np.array([
        [0, 0, 0],
        [arista, 0, 0],
        [arista / 2, h_tri, 0],
        [arista / 2, h_tri / 3, altura]  # Vértice superior centrado sobre el baricentro
    ])
    caras = [
        [v[0], v[1], v[2]], [v[0], v[1], v[3]],
        [v[1], v[2], v[3]], [v[2], v[0], v[3]]
    ]
    dibujar_poliedro(ax, caras, '#2ec4b6', '#cbf3f0')
    
    cx, cy, cz = arista / 2, h_tri / 3, altura / 4
    volumen = (arista ** 3) / (6 * math.sqrt(2))
    area_sup = math.sqrt(3) * (arista ** 2)
    titulo = f"TETRAEDRO REGULAR (Arista: {arista})\nVolumen: {volumen:.2f}  |  Área Sup.: {area_sup:.2f}"
    limite = arista * 1.25

# 9. PRISMA TRIANGULAR (Base triángulo equilátero)
elif opcion == "9":
    lado_base = float(input("Ingresa el lado del triángulo equilátero base: "))
    altura = float(input("Ingresa la altura (longitud) del prisma: "))
    h_tri = lado_base * math.sqrt(3) / 2
    
    v = np.array([
        [0, 0, 0], [lado_base, 0, 0], [lado_base / 2, h_tri, 0],
        [0, 0, altura], [lado_base, 0, altura], [lado_base / 2, h_tri, altura]
    ])
    caras = [
        [v[0], v[1], v[2]], [v[3], v[4], v[5]],  # Tapas triangulares
        [v[0], v[1], v[4], v[3]],
        [v[1], v[2], v[5], v[4]],
        [v[2], v[0], v[3], v[5]]
    ]
    dibujar_poliedro(ax, caras, '#8338ec', '#ffbe0b')
    
    cx, cy, cz = lado_base / 2, h_tri / 3, altura / 2
    area_base = (math.sqrt(3) / 4) * (lado_base ** 2)
    volumen = area_base * altura
    area_sup = 2 * area_base + 3 * lado_base * altura
    titulo = f"PRISMA TRIANGULAR (Lado: {lado_base}, Altura: {altura})\nVolumen: {volumen:.2f}  |  Área Sup.: {area_sup:.2f}"
    limite = max(lado_base, altura) * 1.25

# 10. TOROIDE (DONA)
elif opcion == "10":
    R = float(input("Ingresa el radio mayor (del centro al tubo): "))
    r = float(input("Ingresa el radio menor (grosor del tubo): "))
    
    u = np.linspace(0, 2 * np.pi, 45)
    v = np.linspace(0, 2 * np.pi, 30)
    u_grid, v_grid = np.meshgrid(u, v)
    
    desplazamiento = R + r
    x_grid = (R + r * np.cos(v_grid)) * np.cos(u_grid) + desplazamiento
    y_grid = (R + r * np.cos(v_grid)) * np.sin(u_grid) + desplazamiento
    z_grid = r * np.sin(v_grid) + r
    
    ax.plot_surface(x_grid, y_grid, z_grid, color='#ff5400', alpha=0.5, edgecolor='none')
    ax.plot_wireframe(x_grid, y_grid, z_grid, color='#ffbd00', alpha=0.15, rstride=5, cstride=6)
    
    cx, cy, cz = desplazamiento, desplazamiento, r
    volumen = 2 * (math.pi ** 2) * R * (r ** 2)
    area_sup = 4 * (math.pi ** 2) * R * r
    titulo = f"TOROIDE 3D (R: {R}, r: {r})\nVolumen: {volumen:.2f}  |  Área Sup.: {area_sup:.2f}"
    limite = (desplazamiento * 2) * 1.15

# 11. ELIPSOIDE
elif opcion == "11":
    a = float(input("Ingresa el semieje X (a): "))
    b = float(input("Ingresa el semieje Y (b): "))
    c = float(input("Ingresa el semieje Z (c): "))
    
    u = np.linspace(0, 2 * np.pi, 40)
    v = np.linspace(0, np.pi, 40)
    x_grid = a * np.outer(np.cos(u), np.sin(v)) + a
    y_grid = b * np.outer(np.sin(u), np.sin(v)) + b
    z_grid = c * np.outer(np.ones(np.size(u)), np.cos(v)) + c
    
    ax.plot_surface(x_grid, y_grid, z_grid, color='#00f5d4', alpha=0.45, edgecolor='none')
    ax.plot_wireframe(x_grid, y_grid, z_grid, color='#9b5de5', alpha=0.18, rstride=5, cstride=5)
    
    cx, cy, cz = a, b, c
    volumen = (4/3) * math.pi * a * b * c
    # Aproximación de Knud Thomsen para área superficial de un elipsoide
    p = 1.6075
    area_sup = 4 * math.pi * (((a**p * b**p + a**p * c**p + b**p * c**p) / 3) ** (1 / p))
    titulo = f"ELIPSOIDE 3D ({a} x {b} x {c})\nVolumen: {volumen:.2f}  |  Área Sup. (aprox.): {area_sup:.2f}"
    limite = max(a, b, c) * 2.2

else:
    print("Opción no válida. Ejecuta de nuevo y elige un número del 1 al 11.")
    plt.close(fig)

if limite is not None:
    ax.scatter([cx], [cy], [cz], color='#ffbe0b', s=120, edgecolors='white', linewidth=1.5, zorder=10, label='Centroide')
    
    ax.plot([cx, cx], [cy, cy], [0, cz], color='#ffbe0b', linestyle='--', linewidth=1.3)
    ax.plot([0, cx], [cy, cy], [0, 0], color='#ffbe0b', linestyle=':', linewidth=1.1)
    ax.plot([cx, cx], [0, cy], [0, 0], color='#ffbe0b', linestyle=':', linewidth=1.1)
    
    ax.text(cx, cy, cz + (limite * 0.08), f"Centroide\n({cx:.2f}, {cy:.2f}, {cz:.2f})", 
            color='#121212', fontweight='bold', fontsize=8.5, ha='center',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#ffbe0b', edgecolor='none', alpha=0.9))

    print(f"\n-> Coordenadas del centroide 3D: X = {cx:.2f}, Y = {cy:.2f}, Z = {cz:.2f}")
    print(f"-> Volumen: {volumen:.2f} | Área Superficial: {area_sup:.2f}")

    ax.xaxis.pane.fill = False
    ax.yaxis.pane.fill = False
    ax.zaxis.pane.fill = False
    ax.xaxis.pane.set_edgecolor('#30363d')
    ax.yaxis.pane.set_edgecolor('#30363d')
    ax.zaxis.pane.set_edgecolor('#30363d')
    ax.grid(True, linestyle='--', alpha=0.3)

    ax.set_xlim(0, limite)
    ax.set_ylim(0, limite)
    ax.set_zlim(0, limite)
    ax.set_box_aspect([1, 1, 1])
    
    ax.set_xlabel("Eje X", color='#8b949e', fontweight='bold')
    ax.set_ylabel("Eje Y", color='#8b949e', fontweight='bold')
    ax.set_zlabel("Eje Z (Altura)", color='#8b949e', fontweight='bold')
    plt.title(titulo, color='white', fontweight='bold', fontsize=11, pad=15)
    
    ax.view_init(elev=25, azim=35)
    plt.tight_layout()
    plt.show()