"""
Ventana Principal de la Aplicación - Versión Mejorada
"""
import sys
from pathlib import Path

# Agregar el directorio raíz al path para los imports
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, date
from controllers import LoginController, VentaController
from models import ProductoModel, MateriaPrimaModel, UsuarioModel
from PIL import Image, ImageTk
import os

# Colores personalizados
COLORES = {
    'fondo_principal': '#ecf0f1',
    'fondo_secundario': '#ffffff',
    'barra_lateral': '#2c3e50',
    'botones': '#e74c3c',
    'botones_hover': '#c0392b',
    'texto_claro': '#ffffff',
    'texto_oscuro': '#2c3e50',
    'exito': '#27ae60',
    'advertencia': '#f39c12',
    'error': '#e74c3c',
    'acento': '#3498db'
}

class MainWindow:
    """Ventana principal de la aplicación con menú de navegación mejorado"""
    
    def __init__(self, usuario, login_controller):
        try:
            print(f"🔄 Inicializando MainWindow para usuario: {usuario['nombre_usuario']}")
            
            self.usuario = usuario
            self.login_controller = login_controller
            
            print("📦 Inicializando VentaController...")
            self.venta_controller = VentaController(usuario['id'])
            
            print("📦 Inicializando ProductoModel...")
            self.producto_model = ProductoModel()
            
            print("📦 Inicializando MateriaPrimaModel...")
            self.materia_prima_model = MateriaPrimaModel()
            
            print("📦 Inicializando UsuarioModel...")
            self.usuario_model = UsuarioModel()
            
            print("📦 Inicializando VentaModel...")
            from models.venta_model import VentaModel
            self.venta_model = VentaModel()
            
            # Guardamos el usuario actual
            self.usuario_actual = usuario
            
            # Verificar si es vendedor
            self.es_vendedor = usuario['rol'].lower() == 'vendedor'
            self.es_admin = usuario['rol'].lower() == 'administrador'
            
            print("🖼️  Creando ventana Tkinter...")
            self.ventana = tk.Tk()
            self.ventana.title("Sistema de Gestión de Panadería")
            self.ventana.geometry("1400x800")
            self.ventana.protocol("WM_DELETE_WINDOW", self._al_cerrar)
            
            # Configurar estilo
            print("🎨 Configurando estilos...")
            self._configurar_estilos()
            
            print("🏗️  Creando interfaz...")
            self._crear_interfaz()
            
            print("📄 Cargando panel de inicio...")
            self._cargar_panel("inicio")
            
            print("✅ MainWindow creada exitosamente. Iniciando mainloop...\n")
            self.ventana.mainloop()
            
        except Exception as e:
            print(f"\n❌ Error en __init__ de MainWindow: {e}\n")
            import traceback
            traceback.print_exc()
            raise
    
    def _configurar_estilos(self):
        """Configura los estilos de la aplicación"""
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('TButton', font=('Arial', 10), padding=10, relief='flat')
        style.configure('TLabel', background=COLORES['fondo_principal'], foreground=COLORES['texto_oscuro'], font=('Arial', 10))
        style.configure('TFrame', background=COLORES['fondo_principal'])
        
        self.ventana.configure(bg=COLORES['fondo_principal'])
    
    def _crear_interfaz(self):
        """Crea la interfaz principal"""
        # Frame superior con información
        frame_superior = tk.Frame(self.ventana, bg=COLORES['barra_lateral'], height=90)
        frame_superior.pack(fill=tk.X, padx=0, pady=0)
        frame_superior.pack_propagate(False)
        
        # Info usuario
        info_frame = tk.Frame(frame_superior, bg=COLORES['barra_lateral'])
        info_frame.pack(side=tk.LEFT, padx=20, pady=15)
        
        nombre_label = tk.Label(info_frame, text=f"👤 {self.usuario['nombre_completo']}", 
                               font=('Arial', 14, 'bold'), bg=COLORES['barra_lateral'], fg=COLORES['texto_claro'])
        nombre_label.pack(anchor=tk.W)
        
        rol_text = "Administrador" if self.es_admin else "Vendedor"
        rol_label = tk.Label(info_frame, text=f"Rol: {rol_text}", font=('Arial', 10), 
                            bg=COLORES['barra_lateral'], fg=COLORES['acento'])
        rol_label.pack(anchor=tk.W)
        
        # Hora
        hora_frame = tk.Frame(frame_superior, bg=COLORES['barra_lateral'])
        hora_frame.pack(side=tk.RIGHT, padx=20, pady=15)
        
        self.hora_label = tk.Label(hora_frame, text="", font=('Arial', 12), 
                                   bg=COLORES['barra_lateral'], fg=COLORES['texto_claro'])
        self.hora_label.pack()
        
        self._actualizar_hora()
        
        # Frame contenedor
        frame_contenedor = tk.Frame(self.ventana, bg=COLORES['fondo_principal'])
        frame_contenedor.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Sidebar
        self.frame_izquierdo = tk.Frame(frame_contenedor, bg=COLORES['barra_lateral'], width=220)
        self.frame_izquierdo.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        self.frame_izquierdo.pack_propagate(False)
        
        titulo_menu = tk.Label(self.frame_izquierdo, text="📋 MENÚ", font=('Arial', 13, 'bold'),
                              bg=COLORES['barra_lateral'], fg=COLORES['texto_claro'])
        titulo_menu.pack(pady=15, padx=10)
        
        separator = tk.Frame(self.frame_izquierdo, bg=COLORES['acento'], height=2)
        separator.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self._crear_menu_lateral()
        
        # Contenido
        self.frame_contenido = tk.Frame(frame_contenedor, bg=COLORES['fondo_secundario'])
        self.frame_contenido.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    
    def _actualizar_hora(self):
        """Actualiza la hora cada segundo"""
        self.hora_label.config(text=datetime.now().strftime('%d/%m/%Y %H:%M:%S'))
        self.ventana.after(1000, self._actualizar_hora)
    
    def _crear_menu_lateral(self):
        """Crea el menú lateral según el rol"""
        botones = []
        
        if self.es_vendedor:
            botones = [
                ("🏠 Inicio", "inicio"),
                ("🛍️  Nuevo Ticket", "ventas"),
                ("📦 Ver Stock", "stock"),
            ]
        else:  # Administrador
            botones = [
                ("🏠 Inicio", "inicio"),
                ("�️  Nuevo Ticket", "ventas"),
                ("�💳 Ventas del Día", "ventas_dia"),
                ("🛒 Productos", "productos"),
                ("🧂 Materia Prima", "materia_prima"),
                ("🏭 Producción", "produccion"),
                ("🚚 Distribución", "distribucion"),
                ("👥 Usuarios", "usuarios"),
                ("📊 Reportes", "reportes")
            ]
        
        for texto, panel in botones:
            btn = tk.Button(self.frame_izquierdo, text=texto, 
                           command=lambda p=panel: self._cargar_panel(p),
                           bg=COLORES['botones'], fg=COLORES['texto_claro'],
                           font=('Arial', 10, 'bold'), padx=10, pady=12,
                           relief=tk.FLAT, cursor='hand2',
                           activebackground=COLORES['botones_hover'],
                           activeforeground=COLORES['texto_claro'])
            btn.pack(fill=tk.X, pady=5, padx=10)
            btn.bind('<Enter>', lambda e, b=btn: b.config(bg=COLORES['botones_hover']))
            btn.bind('<Leave>', lambda e, b=btn: b.config(bg=COLORES['botones']))
        
        # Separator
        tk.Frame(self.frame_izquierdo, bg=COLORES['acento'], height=1).pack(fill=tk.X, padx=10, pady=15)
        
        # Botón Cerrar Sesión
        btn_salir = tk.Button(self.frame_izquierdo, text="🚪 Cerrar Sesión",
                             command=self._cerrar_sesion,
                             bg=COLORES['error'], fg=COLORES['texto_claro'],
                             font=('Arial', 10, 'bold'), padx=10, pady=12,
                             relief=tk.FLAT, cursor='hand2',
                             activebackground='#c0392b')
        btn_salir.pack(fill=tk.X, pady=5, padx=10)
    
    def _cargar_panel(self, panel):
        """Carga el panel especificado"""
        for widget in self.frame_contenido.winfo_children():
            widget.destroy()
        
        if panel == "inicio":
            self._panel_inicio()
        elif panel == "ventas":
            self._panel_ventas()
        elif panel == "ventas_dia" and self.es_admin:
            self._panel_ventas_dia()
        elif panel == "productos" and self.es_admin:
            self._panel_productos()
        elif panel == "materia_prima" and self.es_admin:
            self._panel_materia_prima()
        elif panel == "stock":
            self._panel_stock()
        elif panel == "produccion" and self.es_admin:
            self._panel_produccion()
        elif panel == "distribucion" and self.es_admin:
            self._panel_distribucion()
        elif panel == "usuarios" and self.es_admin:
            self._panel_usuarios()
        elif panel == "reportes" and self.es_admin:
            self._panel_reportes()
    
    def _panel_inicio(self):
        """Panel de inicio profesional"""
        frame = tk.Frame(self.frame_contenido, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Título
        titulo = tk.Label(frame, text=f"Bienvenido, {self.usuario['nombre_completo']}", 
                         font=('Arial', 22, 'bold'), bg=COLORES['fondo_secundario'], 
                         fg=COLORES['texto_oscuro'])
        titulo.pack(pady=20, anchor=tk.W)
        
        # Frame principal con dos columnas
        main_frame = tk.Frame(frame, bg=COLORES['fondo_secundario'])
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Columna izquierda - Info
        left_frame = tk.Frame(main_frame, bg=COLORES['fondo_secundario'])
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        info_box = tk.Frame(left_frame, bg=COLORES['fondo_principal'], relief=tk.RAISED, bd=1)
        info_box.pack(fill=tk.X, pady=10)
        
        info_titulo = tk.Label(info_box, text="📋 Información de Sesión", font=('Arial', 12, 'bold'),
                              bg=COLORES['fondo_principal'], fg=COLORES['texto_oscuro'])
        info_titulo.pack(pady=(10, 5), padx=15, anchor=tk.W)
        
        info_content = f"""
Usuario: {self.usuario['nombre_usuario']}
Rol: {self.usuario['rol']}
Email: {self.usuario['email']}
Acceso: {datetime.now().strftime('%d/%m/%Y %H:%M')}
        """
        
        info_label = tk.Label(info_box, text=info_content, font=('Arial', 10),
                             bg=COLORES['fondo_principal'], fg=COLORES['texto_oscuro'],
                             justify=tk.LEFT)
        info_label.pack(pady=10, padx=15, anchor=tk.W)
        
        # Estadísticas
        if self.es_admin:
            stats_box = tk.Frame(left_frame, bg=COLORES['fondo_principal'], relief=tk.RAISED, bd=1)
            stats_box.pack(fill=tk.X, pady=10)
            
            stats_titulo = tk.Label(stats_box, text="📊 Estadísticas Rápidas", font=('Arial', 12, 'bold'),
                                   bg=COLORES['fondo_principal'], fg=COLORES['texto_oscuro'])
            stats_titulo.pack(pady=(10, 5), padx=15, anchor=tk.W)
            
            productos = self.producto_model.obtener_todos_productos()
            materia = self.materia_prima_model.obtener_todos()
            usuarios = self.usuario_model.obtener_todos()
            
            stats_content = f"""
Total de Productos: {len(productos)}
Total de Materia Prima: {len(materia)}
Total de Usuarios: {len(usuarios)}
            """
            
            stats_label = tk.Label(stats_box, text=stats_content, font=('Arial', 10),
                                  bg=COLORES['fondo_principal'], fg=COLORES['texto_oscuro'],
                                  justify=tk.LEFT)
            stats_label.pack(pady=10, padx=15, anchor=tk.W)
        
        # Columna derecha - Accesos rápidos
        right_frame = tk.Frame(main_frame, bg=COLORES['fondo_secundario'])
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        atajos_titulo = tk.Label(right_frame, text="🔗 Accesos Rápidos", font=('Arial', 12, 'bold'),
                                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro'])
        atajos_titulo.pack(pady=(0, 10), anchor=tk.W)
        
        if self.es_vendedor:
            tk.Button(right_frame, text="🛍️  Nuevo Ticket de Venta", 
                     command=lambda: self._cargar_panel("ventas"),
                     bg=COLORES['acento'], fg=COLORES['texto_claro'],
                     font=('Arial', 11, 'bold'), relief=tk.FLAT, cursor='hand2',
                     padx=15, pady=12).pack(fill=tk.X, pady=5)
            tk.Button(right_frame, text="📦 Ver Stock Disponible",
                     command=lambda: self._cargar_panel("stock"),
                     bg=COLORES['acento'], fg=COLORES['texto_claro'],
                     font=('Arial', 11, 'bold'), relief=tk.FLAT, cursor='hand2',
                     padx=15, pady=12).pack(fill=tk.X, pady=5)
        else:
            tk.Button(right_frame, text="💳 Ver Ventas de Hoy",
                     command=lambda: self._cargar_panel("ventas_dia"),
                     bg=COLORES['acento'], fg=COLORES['texto_claro'],
                     font=('Arial', 11, 'bold'), relief=tk.FLAT, cursor='hand2',
                     padx=15, pady=12).pack(fill=tk.X, pady=5)
            tk.Button(right_frame, text="🛒 Gestionar Productos",
                     command=lambda: self._cargar_panel("productos"),
                     bg=COLORES['acento'], fg=COLORES['texto_claro'],
                     font=('Arial', 11, 'bold'), relief=tk.FLAT, cursor='hand2',
                     padx=15, pady=12).pack(fill=tk.X, pady=5)
            tk.Button(right_frame, text="🧂 Gestionar Materia Prima",
                     command=lambda: self._cargar_panel("materia_prima"),
                     bg=COLORES['acento'], fg=COLORES['texto_claro'],
                     font=('Arial', 11, 'bold'), relief=tk.FLAT, cursor='hand2',
                     padx=15, pady=12).pack(fill=tk.X, pady=5)
            tk.Button(right_frame, text="👥 Gestionar Usuarios",
                     command=lambda: self._cargar_panel("usuarios"),
                     bg=COLORES['acento'], fg=COLORES['texto_claro'],
                     font=('Arial', 11, 'bold'), relief=tk.FLAT, cursor='hand2',
                     padx=15, pady=12).pack(fill=tk.X, pady=5)
    
    def _panel_ventas(self):
        """Panel de ventas TPV profesional - simple y funcional"""
        frame = tk.Frame(self.frame_contenido, bg=COLORES['fondo_principal'])
        frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Header
        header = tk.Frame(frame, bg=COLORES['botones'], height=60)
        header.pack(fill=tk.X, padx=0, pady=0)
        header.pack_propagate(False)
        tk.Label(header, text="💳 SISTEMA TPV - PUNTO DE VENTA", font=('Arial', 16, 'bold'),
                bg=COLORES['botones'], fg=COLORES['texto_claro']).pack(side=tk.LEFT, padx=20, pady=15)
        
        # Contenido principal
        main_frame = tk.Frame(frame, bg=COLORES['fondo_principal'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # ===== LADO IZQUIERDO - PRODUCTOS =====
        left_panel = tk.Frame(main_frame, bg=COLORES['fondo_secundario'], relief=tk.RAISED, bd=1)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 5), pady=10)
        
        tk.Label(left_panel, text="📦 Productos", font=('Arial', 12, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(pady=10, padx=10, anchor=tk.W)
        
        # Canvas con grid de productos
        canvas_prod = tk.Canvas(left_panel, bg=COLORES['fondo_principal'], highlightthickness=0)
        scrollbar_prod = ttk.Scrollbar(left_panel, orient="vertical", command=canvas_prod.yview)
        frame_productos = tk.Frame(canvas_prod, bg=COLORES['fondo_principal'])
        
        frame_productos.bind("<Configure>", lambda e: canvas_prod.configure(scrollregion=canvas_prod.bbox("all")))
        canvas_prod.create_window((0, 0), window=frame_productos, anchor="nw")
        canvas_prod.configure(yscrollcommand=scrollbar_prod.set)
        
        # ===== LADO DERECHO - CARRITO =====
        right_panel = tk.Frame(main_frame, bg=COLORES['fondo_secundario'], relief=tk.RAISED, bd=1, width=350)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(5, 10), pady=10)
        right_panel.pack_propagate(False)
        
        tk.Label(right_panel, text="🧮 Carrito", font=('Arial', 12, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(pady=10, padx=10, anchor=tk.W)
        
        # Área de items en carrito
        cart_frame = tk.Frame(right_panel, bg=COLORES['fondo_principal'], relief=tk.SOLID, bd=1)
        cart_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        items_canvas = tk.Canvas(cart_frame, bg=COLORES['fondo_principal'], highlightthickness=0)
        items_scrollbar = ttk.Scrollbar(cart_frame, orient="vertical", command=items_canvas.yview)
        self.items_carrito_frame = tk.Frame(items_canvas, bg=COLORES['fondo_principal'])
        self.items_carrito_frame.bind("<Configure>", lambda e: items_canvas.configure(scrollregion=items_canvas.bbox("all")))
        items_canvas.create_window((0, 0), window=self.items_carrito_frame, anchor="nw")
        items_canvas.configure(yscrollcommand=items_scrollbar.set)
        
        items_canvas.pack(side="left", fill="both", expand=True)
        items_scrollbar.pack(side="right", fill="y")
        
        # Separador
        tk.Frame(right_panel, bg=COLORES['botones'], height=2).pack(fill=tk.X, padx=10, pady=10)
        
        # Total
        total_frame = tk.Frame(right_panel, bg=COLORES['exito'], relief=tk.SOLID, bd=2)
        total_frame.pack(fill=tk.X, padx=10, pady=10)
        tk.Label(total_frame, text="TOTAL:", font=('Arial', 11, 'bold'),
                bg=COLORES['exito'], fg=COLORES['texto_claro']).pack(side=tk.LEFT, padx=10, pady=5)
        self.label_total_caja = tk.Label(total_frame, text="$0.00", font=('Arial', 14, 'bold'),
                                        bg=COLORES['exito'], fg=COLORES['texto_claro'])
        self.label_total_caja.pack(side=tk.RIGHT, padx=10, pady=5)
        
        # Botones
        btn_frame = tk.Frame(right_panel, bg=COLORES['fondo_secundario'])
        btn_frame.pack(fill=tk.X, padx=10, pady=10)
        tk.Button(btn_frame, text="✅ Finalizar", font=('Arial', 10, 'bold'),
                 bg=COLORES['exito'], fg=COLORES['texto_claro'], relief=tk.FLAT,
                 cursor='hand2', padx=10, pady=8).pack(fill=tk.X, pady=3)
        tk.Button(btn_frame, text="🗑️ Limpiar", font=('Arial', 10, 'bold'),
                 bg=COLORES['advertencia'], fg=COLORES['texto_claro'], relief=tk.FLAT,
                 cursor='hand2', padx=10, pady=8).pack(fill=tk.X, pady=3)
        
        # ===== CARRITO Y FUNCIONES =====
        self.carrito = []
        productos = self.producto_model.obtener_todos_productos()
        
        def actualizar_carrito():
            """Actualiza la visualización del carrito"""
            for widget in self.items_carrito_frame.winfo_children():
                widget.destroy()
            
            if not self.carrito:
                tk.Label(self.items_carrito_frame, text="Carrito vacío", font=('Arial', 10),
                        bg=COLORES['fondo_principal'], fg=COLORES['advertencia']).pack(pady=20)
                self.label_total_caja.config(text="$0.00")
            else:
                total = 0
                for idx, item in enumerate(self.carrito):
                    subtotal = item['cantidad'] * item['precio']
                    total += subtotal
                    
                    item_frame = tk.Frame(self.items_carrito_frame, bg=COLORES['fondo_principal'], relief=tk.SOLID, bd=1)
                    item_frame.pack(fill=tk.X, padx=3, pady=3)
                    
                    info = tk.Frame(item_frame, bg=COLORES['fondo_principal'])
                    info.pack(fill=tk.X, padx=5, pady=(5, 2), side=tk.LEFT, expand=True)
                    
                    tk.Label(info, text=item['nombre'], font=('Arial', 9, 'bold'),
                            bg=COLORES['fondo_principal'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W)
                    tk.Label(info, text=f"${item['precio']:.2f} x {item['cantidad']} = ${subtotal:.2f}",
                            font=('Arial', 8), bg=COLORES['fondo_principal'], fg=COLORES['acento']).pack(anchor=tk.W)
                    
                    def quitar(i=idx):
                        self.carrito.pop(i)
                        actualizar_carrito()
                    
                    tk.Button(item_frame, text="❌", font=('Arial', 8), bg=COLORES['error'],
                             fg=COLORES['texto_claro'], relief=tk.FLAT, command=quitar, padx=3).pack(side=tk.RIGHT, padx=5, pady=5)
                
                self.label_total_caja.config(text=f"${total:,.2f}")
        
        def agregar_producto(prod):
            """Agrega un producto al carrito"""
            if prod['stock'] <= 0:
                messagebox.showwarning("Sin Stock", f"No hay stock de {prod['nombre']}")
                return
            
            for item in self.carrito:
                if item['id'] == prod['id']:
                    if item['cantidad'] + 1 > prod['stock']:
                        messagebox.showwarning("Stock","No hay más stock disponible")
                        return
                    item['cantidad'] += 1
                    actualizar_carrito()
                    return
            
            self.carrito.append({'id': prod['id'], 'nombre': prod['nombre'], 'precio': prod['precio'], 'cantidad': 1, 'stock': prod['stock']})
            actualizar_carrito()
        
        def finalizar():
            """Finaliza la venta"""
            if not self.carrito:
                messagebox.showwarning("Vacío", "Agregue productos al carrito")
                return
            
            total = float(self.label_total_caja.cget("text").replace("$", "").replace(",", ""))
            try:
                ticket = self.venta_model.generador_numero_ticket()
                venta_id = self.venta_model.crear_venta(numero_ticket=ticket, usuario_id=self.usuario_actual['id'], total=total)
                
                for item in self.carrito:
                    self.venta_model.agregar_detalle_venta(venta_id, item['id'], item['cantidad'], item['precio'])
                    self.producto_model.actualizar_stock(item['id'], item['stock'] - item['cantidad'])
                
                messagebox.showinfo("✅ Venta", f"Ticket #{ticket}\nTotal: ${total:,.2f}")
                self.carrito = []
                actualizar_carrito()
            except Exception as e:
                messagebox.showerror("Error", f"Error: {str(e)}")
        
        # Asignar comandos a botones
        btn_frame.winfo_children()[0].config(command=finalizar)
        btn_frame.winfo_children()[1].config(command=lambda: (self.carrito.clear(), actualizar_carrito()))
        
        # ===== GRID DE PRODUCTOS =====
        grid_frame = tk.Frame(frame_productos, bg=COLORES['fondo_principal'])
        grid_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Función auxiliar para crear botón de producto (evita problemas de closure)
        def crear_boton_producto(grid_parent, row, col, producto):
            """Crea un botón de producto funcional"""
            # Crear frame del producto
            prod_frame = tk.Frame(grid_parent, bg=COLORES['fondo_secundario'], relief=tk.RAISED, bd=2, width=140, height=180)
            prod_frame.grid(row=row, column=col, padx=5, pady=5, sticky='nsew')
            prod_frame.pack_propagate(False)
            
            # Crear botón con lambda que captura el producto directamente
            btn = tk.Button(prod_frame, 
                           command=lambda p=producto: agregar_producto(p),
                           bg=COLORES['fondo_secundario'], 
                           relief=tk.FLAT, bd=0, highlightthickness=0, 
                           activebackground=COLORES['fondo_principal'],
                           cursor='hand2', width=16, height=9)
            btn.pack(fill=tk.BOTH, expand=True)
            
            # Agregar contenido al botón
            # Imagen
            img_path = os.path.join('images', 'productos', f"{producto['id']}.png")
            if os.path.exists(img_path):
                try:
                    img = Image.open(img_path)
                    img.thumbnail((120, 100), Image.Resampling.LANCZOS)
                    photo = ImageTk.PhotoImage(img)
                    # Guardar la imagen para evitar que se limpie
                    if not hasattr(btn, 'images'):
                        btn.images = []
                    btn.images.append(photo)
                    tk.Label(btn, image=photo, bg=COLORES['fondo_secundario']).pack(pady=(5, 2))
                except:
                    tk.Label(btn, text="Sin imagen", font=('Arial', 10), bg=COLORES['fondo_secundario'], 
                            fg=COLORES['advertencia']).pack(pady=(5, 2))
            else:
                tk.Label(btn, text="Sin imagen", font=('Arial', 10), bg=COLORES['fondo_secundario'], 
                        fg=COLORES['advertencia']).pack(pady=(5, 2))
            
            # Nombre
            tk.Label(btn, text=producto['nombre'][:12], font=('Arial', 9, 'bold'),
                    bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro'], wraplength=110).pack(pady=(0, 1))
            
            # Precio
            tk.Label(btn, text=f"${producto['precio']:.2f}", font=('Arial', 9),
                    bg=COLORES['fondo_secundario'], fg=COLORES['acento']).pack(pady=(0, 5))
        
        # Crear todos los botones de productos
        for idx, prod in enumerate(productos):
            col = idx % 3
            row = idx // 3
            crear_boton_producto(grid_frame, row, col, prod)
        
        canvas_prod.pack(side="left", fill="both", expand=True)
        scrollbar_prod.pack(side="right", fill="y")
        
        # Inicializar
        actualizar_carrito()
    
    def _panel_ventas_dia(self):
        """Panel de ventas del día"""
        frame = tk.Frame(self.frame_contenido, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        titulo = tk.Label(frame, text=f"💳 Ventas del Día - {datetime.now().strftime('%d/%m/%Y')}", 
                         font=('Arial', 16, 'bold'), bg=COLORES['fondo_secundario'], 
                         fg=COLORES['texto_oscuro'])
        titulo.pack(pady=20)
        
        ventas = self.venta_controller.venta_model.obtener_ventas_por_fecha(
            date.today().isoformat(), date.today().isoformat())
        
        # Estadísticas
        stats_frame = tk.Frame(frame, bg=COLORES['fondo_principal'], relief=tk.RAISED, bd=1)
        stats_frame.pack(fill=tk.X, pady=20, padx=20)
        
        total_ventas = len(ventas)
        total_dinero = sum(float(v['total']) for v in ventas) if ventas else 0
        
        stats_texto = f"📊 Total de Ventas: {total_ventas} | Ingresos Totales: ${total_dinero:,.2f} | Promedio: ${total_dinero / total_ventas if total_ventas > 0 else 0:,.2f}"
        
        stats_label = tk.Label(stats_frame, text=stats_texto, font=('Arial', 12, 'bold'),
                              bg=COLORES['fondo_principal'], fg=COLORES['exito'],
                              justify=tk.LEFT, padx=20, pady=15)
        stats_label.pack()
        
        # Lista de ventas
        if ventas:
            lista_frame = tk.Frame(frame, bg=COLORES['fondo_principal'], relief=tk.RAISED, bd=1)
            lista_frame.pack(fill=tk.BOTH, expand=True, pady=20, padx=20)
            
            # Encabezados
            encabezado_frame = tk.Frame(lista_frame, bg=COLORES['botones'])
            encabezado_frame.pack(fill=tk.X, padx=10, pady=10)
            
            tk.Label(encabezado_frame, text="Ticket", font=('Arial', 10, 'bold'), bg=COLORES['botones'], 
                    fg=COLORES['texto_claro'], width=15).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Hora", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=12).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Total", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=15).pack(side=tk.LEFT, padx=5, pady=5)
            
            # Ventas
            for venta in ventas:
                venta_frame = tk.Frame(lista_frame, bg=COLORES['fondo_secundario'])
                venta_frame.pack(fill=tk.X, padx=10, pady=2)
                
                tk.Label(venta_frame, text=venta['numero_ticket'], font=('Arial', 10),
                        bg=COLORES['fondo_secundario'], width=15).pack(side=tk.LEFT, padx=5, pady=3)
                tk.Label(venta_frame, text=venta['fecha_venta'][-8:], font=('Arial', 10),
                        bg=COLORES['fondo_secundario'], width=12).pack(side=tk.LEFT, padx=5, pady=3)
                tk.Label(venta_frame, text=f"${float(venta['total']):,.2f}", font=('Arial', 10, 'bold'),
                        bg=COLORES['fondo_secundario'], fg=COLORES['exito'], width=15).pack(side=tk.LEFT, padx=5, pady=3)
        else:
            sin_ventas = tk.Label(frame, text="No hay ventas registradas para hoy",
                                 font=('Arial', 12), bg=COLORES['fondo_principal'],
                                 fg=COLORES['advertencia'], padx=20, pady=40, relief=tk.RAISED, bd=1)
            sin_ventas.pack(fill=tk.X, pady=20, padx=20)
    
    def _panel_productos(self):
        """Panel de gestión de productos"""
        frame = tk.Frame(self.frame_contenido, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        titulo = tk.Label(frame, text="🛒 Gestión de Productos", font=('Arial', 16, 'bold'),
                         bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro'])
        titulo.pack(pady=20)
        
        # Botón nuevo
        opciones_frame = tk.Frame(frame, bg=COLORES['fondo_secundario'])
        opciones_frame.pack(fill=tk.X, pady=10)
        
        tk.Button(opciones_frame, text="➕ Nuevo Producto", font=('Arial', 10, 'bold'),
                 bg=COLORES['exito'], fg=COLORES['texto_claro'], padx=15, pady=10,
                 relief=tk.FLAT, cursor='hand2', command=self._form_nuevo_producto).pack(side=tk.LEFT, padx=5)
        
        # Lista
        lista_frame = tk.Frame(frame, bg=COLORES['fondo_principal'], relief=tk.RAISED, bd=1)
        lista_frame.pack(fill=tk.BOTH, expand=True, pady=20, padx=20)
        
        productos = self.producto_model.obtener_todos_productos()
        
        if productos:
            # Encabezados
            encabezado_frame = tk.Frame(lista_frame, bg=COLORES['botones'])
            encabezado_frame.pack(fill=tk.X, padx=10, pady=10)
            
            tk.Label(encabezado_frame, text="Nombre", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=20).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Categoría", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=15).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Precio", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=12).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Stock", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=10).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Acciones", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=20).pack(side=tk.LEFT, padx=5, pady=5)
            
            # Canvas scroll
            canvas_frame = tk.Frame(lista_frame, bg=COLORES['fondo_principal'])
            canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            canvas = tk.Canvas(canvas_frame, bg=COLORES['fondo_principal'], highlightthickness=0)
            scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
            scrollable_frame = tk.Frame(canvas, bg=COLORES['fondo_principal'])
            
            scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            # Productos
            for prod in productos:
                prod_frame = tk.Frame(scrollable_frame, bg=COLORES['fondo_secundario'], relief=tk.RAISED, bd=1)
                prod_frame.pack(fill=tk.X, pady=2, padx=2)
                
                tk.Label(prod_frame, text=prod['nombre'][:20], font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=20).pack(side=tk.LEFT, padx=5, pady=5)
                tk.Label(prod_frame, text=prod['categoria'][:15], font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=15).pack(side=tk.LEFT, padx=5, pady=5)
                tk.Label(prod_frame, text=f"${prod['precio']:.2f}", font=('Arial', 9, 'bold'),
                        bg=COLORES['fondo_secundario'], fg=COLORES['exito'], width=12).pack(side=tk.LEFT, padx=5, pady=5)
                
                color_stock = COLORES['error'] if prod['stock'] == 0 else COLORES['exito']
                tk.Label(prod_frame, text=str(prod['stock']), font=('Arial', 9, 'bold'),
                        bg=COLORES['fondo_secundario'], fg=color_stock, width=10).pack(side=tk.LEFT, padx=5, pady=5)
                
                btn_frame = tk.Frame(prod_frame, bg=COLORES['fondo_secundario'])
                btn_frame.pack(side=tk.LEFT, padx=5, pady=5)
                
                tk.Button(btn_frame, text="📝 Editar", font=('Arial', 8), bg=COLORES['acento'],
                         fg=COLORES['texto_claro'], relief=tk.FLAT, cursor='hand2',
                         command=lambda p=prod: self._form_editar_producto(p)).pack(side=tk.LEFT, padx=2)
                tk.Button(btn_frame, text="❌ Eliminar", font=('Arial', 8), bg=COLORES['error'],
                         fg=COLORES['texto_claro'], relief=tk.FLAT, cursor='hand2',
                         command=lambda p=prod: self._eliminar_producto(p)).pack(side=tk.LEFT, padx=2)
            
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
        else:
            sin_productos = tk.Label(lista_frame, text="No hay productos registrados\n\nHaz clic en 'Nuevo Producto' para agregar uno",
                                    font=('Arial', 12), bg=COLORES['fondo_principal'],
                                    fg=COLORES['advertencia'], padx=20, pady=40)
            sin_productos.pack()
    
    def _form_nuevo_producto(self):
        """Formulario profesional para crear producto"""
        ventana_form = tk.Toplevel(self.ventana)
        ventana_form.title("Nuevo Producto")
        ventana_form.geometry("500x420")
        ventana_form.resizable(False, False)
        ventana_form.configure(bg=COLORES['fondo_secundario'])
        
        # Header profesional
        header = tk.Frame(ventana_form, bg=COLORES['botones'], height=50)
        header.pack(fill=tk.X, padx=0, pady=0)
        header.pack_propagate(False)
        
        tk.Label(header, text="🛒 Nuevo Producto", font=('Arial', 14, 'bold'),
                bg=COLORES['botones'], fg=COLORES['texto_claro']).pack(side=tk.LEFT, padx=20, pady=15)
        
        # Contenido
        frame = tk.Frame(ventana_form, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        # Nombre
        tk.Label(frame, text="📝 Nombre del Producto*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_nombre = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_nombre.pack(pady=(0, 15), fill=tk.X, ipady=8)
        entry_nombre.focus()
        
        # Categoría
        tk.Label(frame, text="🏷️  Categoría*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        combo_categoria = ttk.Combobox(frame, values=['Pan', 'Bollería', 'Bebidas', 'Dulces', 'Otros'],
                                       font=('Arial', 11), state='readonly', width=42)
        combo_categoria.pack(pady=(0, 15), fill=tk.X, ipady=6)
        
        # Precio
        tk.Label(frame, text="💵 Precio ($)*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_precio = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_precio.pack(pady=(0, 15), fill=tk.X, ipady=8)
        entry_precio.insert(0, "0.00")
        
        # Stock
        tk.Label(frame, text="📦 Stock Inicial*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_stock = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_stock.pack(pady=(0, 25), fill=tk.X, ipady=8)
        entry_stock.insert(0, "0")
        
        # Botones
        btn_frame = tk.Frame(frame, bg=COLORES['fondo_secundario'])
        btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        def guardar():
            try:
                nombre = entry_nombre.get().strip()
                categoria = combo_categoria.get()
                precio = float(entry_precio.get())
                stock = int(entry_stock.get())
                
                if not nombre or not categoria:
                    messagebox.showwarning("Validación", "Por favor complete todos los campos marcados con *")
                    return
                
                if precio < 0 or stock < 0:
                    messagebox.showwarning("Validación", "El precio y stock no pueden ser negativos")
                    return
                
                self.producto_model.crear_producto(nombre, "", categoria, precio, stock)
                messagebox.showinfo("✅ Éxito", "Producto creado correctamente")
                ventana_form.destroy()
                self._cargar_panel("productos")
            except ValueError:
                messagebox.showerror("❌ Error", "Ingrese valores numéricos válidos para precio y stock")
        
        tk.Button(btn_frame, text="✅ Guardar Producto", command=guardar,
                 bg=COLORES['exito'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        tk.Button(btn_frame, text="❌ Cancelar", command=ventana_form.destroy,
                 bg=COLORES['error'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    def _form_editar_producto(self, producto):
        """Formulario profesional para editar producto"""
        ventana_form = tk.Toplevel(self.ventana)
        ventana_form.title("Editar Producto")
        ventana_form.geometry("500x480")
        ventana_form.resizable(False, False)
        ventana_form.configure(bg=COLORES['fondo_secundario'])
        
        # Header profesional
        header = tk.Frame(ventana_form, bg=COLORES['botones'], height=50)
        header.pack(fill=tk.X, padx=0, pady=0)
        header.pack_propagate(False)
        
        tk.Label(header, text=f"📝 Editar Producto: {producto['nombre']}", font=('Arial', 13, 'bold'),
                bg=COLORES['botones'], fg=COLORES['texto_claro']).pack(side=tk.LEFT, padx=20, pady=15)
        
        # Contenido
        frame = tk.Frame(ventana_form, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        # Nombre
        tk.Label(frame, text="📝 Nombre*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_nombre = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_nombre.insert(0, producto['nombre'])
        entry_nombre.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        # Categoría
        tk.Label(frame, text="🏷️  Categoría*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        combo_categoria = ttk.Combobox(frame, values=['Pan', 'Bollería', 'Bebidas', 'Dulces', 'Otros'], 
                                       font=('Arial', 11), state='readonly', width=42)
        combo_categoria.set(producto['categoria'])
        combo_categoria.pack(pady=(0, 15), fill=tk.X, ipady=6)
        
        # Precio
        tk.Label(frame, text="💵 Precio ($)*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_precio = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_precio.insert(0, str(producto['precio']))
        entry_precio.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        # Stock
        tk.Label(frame, text="📦 Stock Actual*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_stock = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_stock.insert(0, str(producto['stock']))
        entry_stock.pack(pady=(0, 25), fill=tk.X, ipady=8)
        
        def guardar():
            try:
                nombre = entry_nombre.get().strip()
                categoria = combo_categoria.get()
                precio = float(entry_precio.get())
                stock = int(entry_stock.get())
                
                if not nombre or not categoria:
                    messagebox.showwarning("Validación", "Complete todos los campos marcados con *")
                    return
                
                if precio < 0 or stock < 0:
                    messagebox.showwarning("Validación", "Precio y stock no pueden ser negativos")
                    return
                
                self.producto_model.actualizar_producto(
                    producto['id'], nombre=nombre, categoria=categoria, precio=precio)
                self.producto_model.actualizar_stock(producto['id'], stock)
                messagebox.showinfo("✅ Éxito", "Producto actualizado correctamente")
                ventana_form.destroy()
                self._cargar_panel("productos")
            except ValueError:
                messagebox.showerror("❌ Error", "Ingrese valores numéricos válidos para precio y stock")
        
        btn_frame = tk.Frame(frame, bg=COLORES['fondo_secundario'])
        btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Button(btn_frame, text="✅ Guardar Cambios", command=guardar,
                 bg=COLORES['exito'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        tk.Button(btn_frame, text="❌ Cancelar", command=ventana_form.destroy,
                 bg=COLORES['error'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    def _eliminar_producto(self, producto):
        """Elimina un producto"""
        if messagebox.askyesno("Confirmar", f"¿Eliminar '{producto['nombre']}'?"):
            self.producto_model.desactivar_producto(producto['id'])
            messagebox.showinfo("Éxito", "Producto eliminado correctamente")
            self._cargar_panel("productos")
    
    def _panel_materia_prima(self):
        """Panel de gestión de materia prima"""
        frame = tk.Frame(self.frame_contenido, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        titulo = tk.Label(frame, text="🧂 Gestión de Materia Prima", font=('Arial', 16, 'bold'),
                         bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro'])
        titulo.pack(pady=20)
        
        # Botón nuevo
        opciones_frame = tk.Frame(frame, bg=COLORES['fondo_secundario'])
        opciones_frame.pack(fill=tk.X, pady=10)
        
        tk.Button(opciones_frame, text="➕ Nuevo Material", font=('Arial', 10, 'bold'),
                 bg=COLORES['exito'], fg=COLORES['texto_claro'], padx=15, pady=10,
                 relief=tk.FLAT, cursor='hand2', command=self._form_nueva_materia_prima).pack(side=tk.LEFT, padx=5)
        
        # Lista
        lista_frame = tk.Frame(frame, bg=COLORES['fondo_principal'], relief=tk.RAISED, bd=1)
        lista_frame.pack(fill=tk.BOTH, expand=True, pady=20, padx=20)
        
        materiales = self.materia_prima_model.obtener_todos()
        
        if materiales:
            # Encabezados
            encabezado_frame = tk.Frame(lista_frame, bg=COLORES['botones'])
            encabezado_frame.pack(fill=tk.X, padx=10, pady=10)
            
            tk.Label(encabezado_frame, text="Nombre", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=20).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Unidad", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=10).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Cantidad", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=12).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Precio Unit.", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=12).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Acciones", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=20).pack(side=tk.LEFT, padx=5, pady=5)
            
            # Canvas scroll
            canvas_frame = tk.Frame(lista_frame, bg=COLORES['fondo_principal'])
            canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            canvas = tk.Canvas(canvas_frame, bg=COLORES['fondo_principal'], highlightthickness=0)
            scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
            scrollable_frame = tk.Frame(canvas, bg=COLORES['fondo_principal'])
            
            scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            for mat in materiales:
                mat_frame = tk.Frame(scrollable_frame, bg=COLORES['fondo_secundario'], relief=tk.RAISED, bd=1)
                mat_frame.pack(fill=tk.X, pady=2, padx=2)
                
                tk.Label(mat_frame, text=mat['nombre'][:20], font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=20).pack(side=tk.LEFT, padx=5, pady=5)
                tk.Label(mat_frame, text=mat['unidad_medida'], font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=10).pack(side=tk.LEFT, padx=5, pady=5)
                tk.Label(mat_frame, text=str(mat['cantidad']), font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=12).pack(side=tk.LEFT, padx=5, pady=5)
                tk.Label(mat_frame, text=f"${mat['precio_unitario']:.2f}", font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=12).pack(side=tk.LEFT, padx=5, pady=5)
                
                btn_frame = tk.Frame(mat_frame, bg=COLORES['fondo_secundario'])
                btn_frame.pack(side=tk.LEFT, padx=5, pady=5)
                
                tk.Button(btn_frame, text="📝 Editar", font=('Arial', 8), bg=COLORES['acento'],
                         fg=COLORES['texto_claro'], relief=tk.FLAT, cursor='hand2',
                         command=lambda m=mat: self._form_editar_materia_prima(m)).pack(side=tk.LEFT, padx=2)
                tk.Button(btn_frame, text="❌ Eliminar", font=('Arial', 8), bg=COLORES['error'],
                         fg=COLORES['texto_claro'], relief=tk.FLAT, cursor='hand2',
                         command=lambda m=mat: self._eliminar_materia_prima(m)).pack(side=tk.LEFT, padx=2)
            
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
        else:
            sin_mat = tk.Label(lista_frame, text="No hay materia prima registrada",
                              font=('Arial', 12), bg=COLORES['fondo_principal'],
                              fg=COLORES['advertencia'], padx=20, pady=40)
            sin_mat.pack()
    
    def _form_nueva_materia_prima(self):
        """Formulario profesional para crear materia prima"""
        ventana_form = tk.Toplevel(self.ventana)
        ventana_form.title("Nueva Materia Prima")
        ventana_form.geometry("500x520")
        ventana_form.resizable(False, False)
        ventana_form.configure(bg=COLORES['fondo_secundario'])
        
        # Header profesional
        header = tk.Frame(ventana_form, bg=COLORES['botones'], height=50)
        header.pack(fill=tk.X, padx=0, pady=0)
        header.pack_propagate(False)
        
        tk.Label(header, text="🧂 Nueva Materia Prima", font=('Arial', 13, 'bold'),
                bg=COLORES['botones'], fg=COLORES['texto_claro']).pack(side=tk.LEFT, padx=20, pady=15)
        
        # Contenido
        frame = tk.Frame(ventana_form, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        tk.Label(frame, text="📝 Nombre*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_nombre = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_nombre.pack(pady=(0, 15), fill=tk.X, ipady=8)
        entry_nombre.focus()
        
        tk.Label(frame, text="🔖 Tipo*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        combo_tipo = ttk.Combobox(frame, values=['Harina', 'Levadura', 'Sal', 'Aceite', 'Azúcar', 'Huevos', 'Mantequilla', 'Otros'],
                                  font=('Arial', 11), state='readonly', width=42)
        combo_tipo.pack(pady=(0, 15), fill=tk.X, ipady=6)
        
        tk.Label(frame, text="📏 Unidad de Medida (kg, L, etc)*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_unidad = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_unidad.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        tk.Label(frame, text="📦 Stock Inicial*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_cantidad = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_cantidad.insert(0, "0")
        entry_cantidad.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        tk.Label(frame, text="💵 Precio Unitario*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_precio = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_precio.insert(0, "0.00")
        entry_precio.pack(pady=(0, 25), fill=tk.X, ipady=8)
        
        def guardar():
            try:
                nombre = entry_nombre.get().strip()
                tipo = combo_tipo.get()
                unidad = entry_unidad.get().strip()
                cantidad = float(entry_cantidad.get())
                precio = float(entry_precio.get())
                
                if not all([nombre, tipo, unidad]):
                    messagebox.showwarning("Validación", "Complete todos los campos marcados con *")
                    return
                
                if cantidad < 0 or precio < 0:
                    messagebox.showwarning("Validación", "Stock y precio no pueden ser negativos")
                    return
                
                self.materia_prima_model.crear(nombre, "", tipo, unidad, cantidad, precio, "")
                messagebox.showinfo("✅ Éxito", "Materia prima registrada correctamente")
                ventana_form.destroy()
                self._cargar_panel("materia_prima")
            except ValueError:
                messagebox.showerror("❌ Error", "Ingrese valores numéricos válidos")
        
        btn_frame = tk.Frame(frame, bg=COLORES['fondo_secundario'])
        btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Button(btn_frame, text="✅ Guardar Material", command=guardar,
                 bg=COLORES['exito'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        tk.Button(btn_frame, text="❌ Cancelar", command=ventana_form.destroy,
                 bg=COLORES['error'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    def _form_editar_materia_prima(self, material):
        """Formulario profesional para editar materia prima"""
        ventana_form = tk.Toplevel(self.ventana)
        ventana_form.title("Editar Materia Prima")
        ventana_form.geometry("500x520")
        ventana_form.resizable(False, False)
        ventana_form.configure(bg=COLORES['fondo_secundario'])
        
        # Header profesional
        header = tk.Frame(ventana_form, bg=COLORES['botones'], height=50)
        header.pack(fill=tk.X, padx=0, pady=0)
        header.pack_propagate(False)
        
        tk.Label(header, text=f"📝 Editar: {material['nombre']}", font=('Arial', 13, 'bold'),
                bg=COLORES['botones'], fg=COLORES['texto_claro']).pack(side=tk.LEFT, padx=20, pady=15)
        
        # Contenido
        frame = tk.Frame(ventana_form, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        tk.Label(frame, text="📝 Nombre*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_nombre = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_nombre.insert(0, material['nombre'])
        entry_nombre.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        tk.Label(frame, text="📏 Unidad de Medida*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_unidad = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_unidad.insert(0, material['unidad_medida'])
        entry_unidad.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        tk.Label(frame, text="📦 Stock Actual*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_cantidad = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_cantidad.insert(0, str(material['stock']))
        entry_cantidad.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        tk.Label(frame, text="💵 Precio Unitario*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_precio = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_precio.insert(0, str(material['precio_unitario']))
        entry_precio.pack(pady=(0, 25), fill=tk.X, ipady=8)
        
        def guardar():
            try:
                nombre = entry_nombre.get().strip()
                unidad = entry_unidad.get().strip()
                cantidad = float(entry_cantidad.get())
                precio = float(entry_precio.get())
                
                if not nombre or not unidad:
                    messagebox.showwarning("Validación", "Complete todos los campos marcados con *")
                    return
                
                if cantidad < 0 or precio < 0:
                    messagebox.showwarning("Validación", "Stock y precio no pueden ser negativos")
                    return
                
                self.materia_prima_model.actualizar(
                    material['id'], 
                    nombre=nombre,
                    unidad_medida=unidad,
                    precio_unitario=precio
                )
                self.materia_prima_model.actualizar_cantidad(material['id'], cantidad)
                messagebox.showinfo("✅ Éxito", "Materia prima actualizada correctamente")
                ventana_form.destroy()
                self._cargar_panel("materia_prima")
            except ValueError:
                messagebox.showerror("❌ Error", "Ingrese valores numéricos válidos")
        
        btn_frame = tk.Frame(frame, bg=COLORES['fondo_secundario'])
        btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Button(btn_frame, text="✅ Guardar Cambios", command=guardar,
                 bg=COLORES['exito'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        tk.Button(btn_frame, text="❌ Cancelar", command=ventana_form.destroy,
                 bg=COLORES['error'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    def _eliminar_materia_prima(self, material):
        """Elimina materia prima"""
        if messagebox.askyesno("Confirmar", f"¿Eliminar '{material['nombre']}'?"):
            self.materia_prima_model.desactivar(material['id'])
            messagebox.showinfo("Éxito", "Materia prima eliminada correctamente")
            self._cargar_panel("materia_prima")
    
    def _panel_usuarios(self):
        """Panel de gestión de usuarios"""
        frame = tk.Frame(self.frame_contenido, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        titulo = tk.Label(frame, text="👥 Gestión de Usuarios", font=('Arial', 16, 'bold'),
                         bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro'])
        titulo.pack(pady=20)
        
        # Botón nuevo
        opciones_frame = tk.Frame(frame, bg=COLORES['fondo_secundario'])
        opciones_frame.pack(fill=tk.X, pady=10)
        
        tk.Button(opciones_frame, text="➕ Nuevo Usuario", font=('Arial', 10, 'bold'),
                 bg=COLORES['exito'], fg=COLORES['texto_claro'], padx=15, pady=10,
                 relief=tk.FLAT, cursor='hand2', command=self._form_nuevo_usuario).pack(side=tk.LEFT, padx=5)
        
        # Lista
        lista_frame = tk.Frame(frame, bg=COLORES['fondo_principal'], relief=tk.RAISED, bd=1)
        lista_frame.pack(fill=tk.BOTH, expand=True, pady=20, padx=20)
        
        usuarios = self.usuario_model.obtener_todos()
        
        if usuarios:
            # Encabezados
            encabezado_frame = tk.Frame(lista_frame, bg=COLORES['botones'])
            encabezado_frame.pack(fill=tk.X, padx=10, pady=10)
            
            tk.Label(encabezado_frame, text="Usuario", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=15).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Nombre Completo", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=25).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Rol", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=15).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Email", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=20).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Acciones", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=20).pack(side=tk.LEFT, padx=5, pady=5)
            
            # Canvas scroll
            canvas_frame = tk.Frame(lista_frame, bg=COLORES['fondo_principal'])
            canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            canvas = tk.Canvas(canvas_frame, bg=COLORES['fondo_principal'], highlightthickness=0)
            scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
            scrollable_frame = tk.Frame(canvas, bg=COLORES['fondo_principal'])
            
            scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            for usr in usuarios:
                usr_frame = tk.Frame(scrollable_frame, bg=COLORES['fondo_secundario'], relief=tk.RAISED, bd=1)
                usr_frame.pack(fill=tk.X, pady=2, padx=2)
                
                tk.Label(usr_frame, text=usr['nombre_usuario'][:15], font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=15).pack(side=tk.LEFT, padx=5, pady=5)
                tk.Label(usr_frame, text=usr['nombre_completo'][:25], font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=25).pack(side=tk.LEFT, padx=5, pady=5)
                tk.Label(usr_frame, text=usr['rol'], font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=15).pack(side=tk.LEFT, padx=5, pady=5)
                tk.Label(usr_frame, text=usr['email'][:20], font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=20).pack(side=tk.LEFT, padx=5, pady=5)
                
                btn_frame = tk.Frame(usr_frame, bg=COLORES['fondo_secundario'])
                btn_frame.pack(side=tk.LEFT, padx=5, pady=5)
                
                if usr['id'] != self.usuario['id']:  # No permitir editar el usuario actual
                    tk.Button(btn_frame, text="📝 Editar", font=('Arial', 8), bg=COLORES['acento'],
                             fg=COLORES['texto_claro'], relief=tk.FLAT, cursor='hand2',
                             command=lambda u=usr: self._form_editar_usuario(u)).pack(side=tk.LEFT, padx=2)
                    tk.Button(btn_frame, text="❌ Eliminar", font=('Arial', 8), bg=COLORES['error'],
                             fg=COLORES['texto_claro'], relief=tk.FLAT, cursor='hand2',
                             command=lambda u=usr: self._eliminar_usuario(u)).pack(side=tk.LEFT, padx=2)
                else:
                    tk.Label(btn_frame, text="(Tu Usuario)", font=('Arial', 8), bg=COLORES['fondo_secundario'],
                            fg=COLORES['advertencia']).pack(side=tk.LEFT, padx=2)
            
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
        else:
            sin_usuos = tk.Label(lista_frame, text="No hay usuarios registrados",
                                font=('Arial', 12), bg=COLORES['fondo_principal'],
                                fg=COLORES['advertencia'], padx=20, pady=40)
            sin_usuos.pack()
    
    def _form_nuevo_usuario(self):
        """Formulario profesional para crear usuario"""
        ventana_form = tk.Toplevel(self.ventana)
        ventana_form.title("Nuevo Usuario")
        ventana_form.geometry("500x560")
        ventana_form.resizable(False, False)
        ventana_form.configure(bg=COLORES['fondo_secundario'])
        
        # Header profesional
        header = tk.Frame(ventana_form, bg=COLORES['botones'], height=50)
        header.pack(fill=tk.X, padx=0, pady=0)
        header.pack_propagate(False)
        
        tk.Label(header, text="👤 Nuevo Usuario", font=('Arial', 13, 'bold'),
                bg=COLORES['botones'], fg=COLORES['texto_claro']).pack(side=tk.LEFT, padx=20, pady=15)
        
        # Contenido
        frame = tk.Frame(ventana_form, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        tk.Label(frame, text="👤 Nombre de Usuario*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_user = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_user.pack(pady=(0, 15), fill=tk.X, ipady=8)
        entry_user.focus()
        
        tk.Label(frame, text="👤 Nombre Completo*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_nombre = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_nombre.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        tk.Label(frame, text="📧 Email*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_email = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_email.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        tk.Label(frame, text="🔒 Contraseña*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_pass = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1, show="•")
        entry_pass.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        tk.Label(frame, text="🎯 Rol*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        combo_rol = ttk.Combobox(frame, values=['Administrador', 'Vendedor'], 
                                font=('Arial', 11), state='readonly', width=42)
        combo_rol.set('Vendedor')
        combo_rol.pack(pady=(0, 25), fill=tk.X, ipady=6)
        
        def guardar():
            try:
                user = entry_user.get().strip()
                nombre = entry_nombre.get().strip()
                email = entry_email.get().strip()
                pwd = entry_pass.get()
                rol = combo_rol.get()
                
                if not all([user, nombre, email, pwd, rol]):
                    messagebox.showwarning("Validación", "Complete todos los campos marcados con *")
                    return
                
                if len(pwd) < 6:
                    messagebox.showwarning("Validación", "La contraseña debe tener al menos 6 caracteres")
                    return
                
                from werkzeug.security import generate_password_hash
                pwd_hash = generate_password_hash(pwd)
                
                self.usuario_model.crear_usuario(user, nombre, email, pwd_hash, rol)
                messagebox.showinfo("✅ Éxito", "Usuario creado correctamente")
                ventana_form.destroy()
                self._cargar_panel("usuarios")
            except Exception as e:
                messagebox.showerror("❌ Error", f"Error al crear usuario: {str(e)}")
        
        btn_frame = tk.Frame(frame, bg=COLORES['fondo_secundario'])
        btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Button(btn_frame, text="✅ Crear Usuario", command=guardar,
                 bg=COLORES['exito'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        tk.Button(btn_frame, text="❌ Cancelar", command=ventana_form.destroy,
                 bg=COLORES['error'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    def _form_editar_usuario(self, usuario):
        """Formulario profesional para editar usuario"""
        ventana_form = tk.Toplevel(self.ventana)
        ventana_form.title("Editar Usuario")
        ventana_form.geometry("500x540")
        ventana_form.resizable(False, False)
        ventana_form.configure(bg=COLORES['fondo_secundario'])
        
        # Header profesional
        header = tk.Frame(ventana_form, bg=COLORES['botones'], height=50)
        header.pack(fill=tk.X, padx=0, pady=0)
        header.pack_propagate(False)
        
        tk.Label(header, text=f"📝 Editar Usuario: {usuario['nombre_usuario']}", font=('Arial', 13, 'bold'),
                bg=COLORES['botones'], fg=COLORES['texto_claro']).pack(side=tk.LEFT, padx=20, pady=15)
        
        # Contenido
        frame = tk.Frame(ventana_form, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        tk.Label(frame, text="👤 Nombre Completo*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_nombre = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_nombre.insert(0, usuario['nombre_completo'])
        entry_nombre.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        tk.Label(frame, text="📧 Email*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_email = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1)
        entry_email.insert(0, usuario['email'])
        entry_email.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        tk.Label(frame, text="🔒 Nueva Contraseña (opcional)", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        entry_pass = tk.Entry(frame, font=('Arial', 11), width=45, relief=tk.SOLID, bd=1, show="•")
        entry_pass.pack(pady=(0, 15), fill=tk.X, ipady=8)
        
        tk.Label(frame, text="🎯 Rol*", font=('Arial', 10, 'bold'),
                bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro']).pack(anchor=tk.W, pady=(0, 3))
        combo_rol = ttk.Combobox(frame, values=['Administrador', 'Vendedor'], 
                                font=('Arial', 11), state='readonly', width=42)
        combo_rol.set(usuario['rol'])
        combo_rol.pack(pady=(0, 25), fill=tk.X, ipady=6)
        
        def guardar():
            try:
                nombre = entry_nombre.get().strip()
                email = entry_email.get().strip()
                pwd = entry_pass.get()
                rol = combo_rol.get()
                
                if not nombre or not email:
                    messagebox.showwarning("Validación", "Complete nombre y email")
                    return
                
                if pwd and len(pwd) < 6:
                    messagebox.showwarning("Validación", "La contraseña debe tener al menos 6 caracteres")
                    return
                
                self.usuario_model.actualizar_usuario(usuario['id'], nombre, email, rol, pwd if pwd else None)
                messagebox.showinfo("✅ Éxito", "Usuario actualizado correctamente")
                ventana_form.destroy()
                self._cargar_panel("usuarios")
            except Exception as e:
                messagebox.showerror("❌ Error", f"Error al actualizar: {str(e)}")
        
        btn_frame = tk.Frame(frame, bg=COLORES['fondo_secundario'])
        btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Button(btn_frame, text="✅ Guardar Cambios", command=guardar,
                 bg=COLORES['exito'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        tk.Button(btn_frame, text="❌ Cancelar", command=ventana_form.destroy,
                 bg=COLORES['error'], fg=COLORES['texto_claro'],
                 font=('Arial', 11, 'bold'), relief=tk.FLAT,
                 cursor='hand2', padx=15, pady=10).pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
    
    def _eliminar_usuario(self, usuario):
        """Elimina un usuario"""
        if messagebox.askyesno("Confirmar", f"¿Eliminar usuario '{usuario['nombre_usuario']}'?"):
            self.usuario_model.desactivar_usuario(usuario['id'])
            messagebox.showinfo("Éxito", "Usuario eliminado correctamente")
            self._cargar_panel("usuarios")
    
    def _panel_stock(self):
        """Panel de vista de stock para vendedor"""
        frame = tk.Frame(self.frame_contenido, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        titulo = tk.Label(frame, text="📦 Stock Disponible", font=('Arial', 16, 'bold'),
                         bg=COLORES['fondo_secundario'], fg=COLORES['texto_oscuro'])
        titulo.pack(pady=20)
        
        lista_frame = tk.Frame(frame, bg=COLORES['fondo_principal'], relief=tk.RAISED, bd=1)
        lista_frame.pack(fill=tk.BOTH, expand=True, pady=20, padx=20)
        
        productos = self.producto_model.obtener_todos_productos()
        
        if productos:
            # Encabezados
            encabezado_frame = tk.Frame(lista_frame, bg=COLORES['botones'])
            encabezado_frame.pack(fill=tk.X, padx=10, pady=10)
            
            tk.Label(encabezado_frame, text="Producto", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=25).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Categoría", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=15).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Precio", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=12).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Stock", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=10).pack(side=tk.LEFT, padx=5, pady=5)
            tk.Label(encabezado_frame, text="Status", font=('Arial', 10, 'bold'), bg=COLORES['botones'],
                    fg=COLORES['texto_claro'], width=15).pack(side=tk.LEFT, padx=5, pady=5)
            
            # Canvas scroll
            canvas_frame = tk.Frame(lista_frame, bg=COLORES['fondo_principal'])
            canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            canvas = tk.Canvas(canvas_frame, bg=COLORES['fondo_principal'], highlightthickness=0)
            scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
            scrollable_frame = tk.Frame(canvas, bg=COLORES['fondo_principal'])
            
            scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            for prod in productos:
                prod_frame = tk.Frame(scrollable_frame, bg=COLORES['fondo_secundario'], relief=tk.RAISED, bd=1)
                prod_frame.pack(fill=tk.X, pady=2, padx=2)
                
                tk.Label(prod_frame, text=prod['nombre'][:25], font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=25).pack(side=tk.LEFT, padx=5, pady=5)
                tk.Label(prod_frame, text=prod['categoria'], font=('Arial', 9),
                        bg=COLORES['fondo_secundario'], width=15).pack(side=tk.LEFT, padx=5, pady=5)
                tk.Label(prod_frame, text=f"${prod['precio']:.2f}", font=('Arial', 9, 'bold'),
                        bg=COLORES['fondo_secundario'], fg=COLORES['exito'], width=12).pack(side=tk.LEFT, padx=5, pady=5)
                tk.Label(prod_frame, text=str(prod['stock']), font=('Arial', 9, 'bold'),
                        bg=COLORES['fondo_secundario'], width=10).pack(side=tk.LEFT, padx=5, pady=5)
                
                if prod['stock'] <= 0:
                    status_text = "❌ Agotado"
                    status_color = COLORES['error']
                else:
                    status_text = "✅ Disponible"
                    status_color = COLORES['exito']
                
                tk.Label(prod_frame, text=status_text, font=('Arial', 9, 'bold'),
                        bg=COLORES['fondo_secundario'], fg=status_color, width=15).pack(side=tk.LEFT, padx=5, pady=5)
            
            canvas.pack(side="left", fill="both", expand=True)
            scrollbar.pack(side="right", fill="y")
        else:
            sin_stock = tk.Label(lista_frame, text="No hay productos registrados",
                                font=('Arial', 12), bg=COLORES['fondo_principal'],
                                fg=COLORES['advertencia'], padx=20, pady=40)
            sin_stock.pack()
    
    def _panel_produccion(self):
        """Panel de producción"""
        frame = tk.Frame(self.frame_contenido, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        titulo = tk.Label(frame, text="🏭 Módulo de Producción", font=('Arial', 16, 'bold'),
                         bg=COLORES['fondo_secundario'])
        titulo.pack(pady=20)
        
        mensaje = tk.Label(frame, text="Este módulo está en desarrollo...",
                          font=('Arial', 11), bg=COLORES['fondo_principal'],
                          fg=COLORES['texto_oscuro'], padx=20, pady=40, relief=tk.RAISED, bd=1)
        mensaje.pack(fill=tk.X, pady=20, padx=20)
    
    def _panel_distribucion(self):
        """Panel de distribución"""
        frame = tk.Frame(self.frame_contenido, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        titulo = tk.Label(frame, text="🚚 Módulo de Distribución", font=('Arial', 16, 'bold'),
                         bg=COLORES['fondo_secundario'])
        titulo.pack(pady=20)
        
        mensaje = tk.Label(frame, text="Este módulo está en desarrollo...",
                          font=('Arial', 11), bg=COLORES['fondo_principal'],
                          fg=COLORES['texto_oscuro'], padx=20, pady=40, relief=tk.RAISED, bd=1)
        mensaje.pack(fill=tk.X, pady=20, padx=20)
    
    def _panel_reportes(self):
        """Panel de reportes"""
        frame = tk.Frame(self.frame_contenido, bg=COLORES['fondo_secundario'])
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        titulo = tk.Label(frame, text="📊 Reportes", font=('Arial', 16, 'bold'),
                         bg=COLORES['fondo_secundario'])
        titulo.pack(pady=20)
        
        mensaje = tk.Label(frame, text="Este módulo está en desarrollo...",
                          font=('Arial', 11), bg=COLORES['fondo_principal'],
                          fg=COLORES['texto_oscuro'], padx=20, pady=40, relief=tk.RAISED, bd=1)
        mensaje.pack(fill=tk.X, pady=20, padx=20)
    
    def _cerrar_sesion(self):
        """Cierra la sesión"""
        if messagebox.askyesno("Cerrar Sesión", "¿Desea cerrar la sesión?"):
            self.login_controller.cerrar_sesion()
            self.ventana.destroy()
    
    def _al_cerrar(self):
        """Manejador para el cierre de la ventana"""
        if messagebox.askyesno("Salir", "¿Desea salir del sistema?"):
            self.login_controller.cerrar_sesion()
            self.ventana.destroy()
