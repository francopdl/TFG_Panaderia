"""
Ventana de Login Mejorada
"""
import sys
from pathlib import Path

# Agregar el directorio raíz al path para los imports
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))

import tkinter as tk
from tkinter import messagebox
from controllers import LoginController

class LoginWindow:
    """Ventana de autenticación mejorada visualmente"""
    
    COLORES = {
        'fondo_gradiente_1': '#1a1a2e',
        'fondo_gradiente_2': '#16213e',
        'primario': '#e74c3c',
        'primario_hover': '#c0392b',
        'texto_claro': '#ffffff',
        'texto_gris': '#bdc3c7',
        'acento': '#3498db',
        'bajo_input': '#0f3460'
    }
    
    def __init__(self, parent=None):
        self.login_controller = LoginController()
        self.resultado = None
        
        if parent:
            self.ventana = tk.Toplevel(parent)
            self.ventana.transient(parent)
            self.ventana.grab_set()
        else:
            self.ventana = tk.Tk()
            self.ventana.protocol("WM_DELETE_WINDOW", self._al_cerrar)
        
        self.ventana.title("Sistema de Gestión de Panadería")
        self.ventana.geometry("900x600")
        self.ventana.resizable(False, False)
        
        # Configurar fondo
        self.ventana.configure(bg=self.COLORES['fondo_gradiente_1'])
        
        self._centrar_ventana()
        self._crear_widgets()
        
        if not parent:
            self.ventana.mainloop()
    
    def _centrar_ventana(self):
        """Centra la ventana en la pantalla"""
        self.ventana.update_idletasks()
        ancho = self.ventana.winfo_width()
        alto = self.ventana.winfo_height()
        
        x = (self.ventana.winfo_screenwidth() // 2) - (ancho // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (alto // 2)
        
        self.ventana.geometry(f"{ancho}x{alto}+{x}+{y}")
    
    def _crear_widgets(self):
        """Crea los widgets de la ventana con diseño profesional"""
        # Frame izquierdo - Branding
        frame_izquierdo = tk.Frame(self.ventana, bg=self.COLORES['fondo_gradiente_2'], width=450)
        frame_izquierdo.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        frame_izquierdo.pack_propagate(False)
        
        # Contenido izquierdo
        contenedor_branding = tk.Frame(frame_izquierdo, bg=self.COLORES['fondo_gradiente_2'])
        contenedor_branding.pack(expand=True, fill=tk.BOTH, padx=40, pady=60)
        
        # Logo/Icono
        logo_label = tk.Label(
            contenedor_branding,
            text="🥐",
            font=('Arial', 100),
            bg=self.COLORES['fondo_gradiente_2'],
            fg=self.COLORES['primario']
        )
        logo_label.pack(pady=20)
        
        # Título
        titulo_label = tk.Label(
            contenedor_branding,
            text="Sistema de Gestión\nde Panadería",
            font=('Arial', 24, 'bold'),
            bg=self.COLORES['fondo_gradiente_2'],
            fg=self.COLORES['texto_claro'],
            justify=tk.CENTER
        )
        titulo_label.pack(pady=20)
        
        # Descripción
        descripcion = tk.Label(
            contenedor_branding,
            text="Control completo de inventario,\nventas y producción",
            font=('Arial', 11),
            bg=self.COLORES['fondo_gradiente_2'],
            fg=self.COLORES['texto_gris'],
            justify=tk.CENTER
        )
        descripcion.pack(pady=15)
        
        # Separator
        separator = tk.Frame(contenedor_branding, bg=self.COLORES['primario'], height=2)
        separator.pack(fill=tk.X, pady=30)
        
        # Información de versión
        version_info = tk.Label(
            contenedor_branding,
            text="Versión 1.0\nAño 2026",
            font=('Arial', 10),
            bg=self.COLORES['fondo_gradiente_2'],
            fg=self.COLORES['acento'],
            justify=tk.CENTER
        )
        version_info.pack(pady=10)
        
        # Frame derecho - Formulario
        frame_derecho = tk.Frame(self.ventana, bg=self.COLORES['fondo_gradiente_1'])
        frame_derecho.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=40, pady=60)
        
        # Título del formulario
        form_titulo = tk.Label(
            frame_derecho,
            text="Iniciar Sesión",
            font=('Arial', 20, 'bold'),
            bg=self.COLORES['fondo_gradiente_1'],
            fg=self.COLORES['texto_claro']
        )
        form_titulo.pack(pady=(0, 30))
        
        # Label Usuario
        user_label = tk.Label(
            frame_derecho,
            text="👤 Usuario",
            font=('Arial', 11, 'bold'),
            bg=self.COLORES['fondo_gradiente_1'],
            fg=self.COLORES['texto_claro']
        )
        user_label.pack(anchor=tk.W, pady=(15, 5))
        
        # Input Usuario
        self.entrada_usuario = tk.Entry(
            frame_derecho,
            font=('Arial', 12),
            bg=self.COLORES['bajo_input'],
            fg=self.COLORES['texto_claro'],
            border=0,
            relief=tk.FLAT,
            insertbackground=self.COLORES['acento']
        )
        self.entrada_usuario.pack(fill=tk.X, pady=(0, 15), ipady=10)
        self.entrada_usuario.focus()
        
        # Separator
        tk.Frame(frame_derecho, bg=self.COLORES['acento'], height=1).pack(fill=tk.X, pady=(0, 15))
        
        # Label Contraseña
        pass_label = tk.Label(
            frame_derecho,
            text="🔐 Contraseña",
            font=('Arial', 11, 'bold'),
            bg=self.COLORES['fondo_gradiente_1'],
            fg=self.COLORES['texto_claro']
        )
        pass_label.pack(anchor=tk.W, pady=(15, 5))
        
        # Input Contraseña
        self.entrada_contraseña = tk.Entry(
            frame_derecho,
            font=('Arial', 12),
            bg=self.COLORES['bajo_input'],
            fg=self.COLORES['texto_claro'],
            border=0,
            relief=tk.FLAT,
            show="•",
            insertbackground=self.COLORES['acento']
        )
        self.entrada_contraseña.pack(fill=tk.X, pady=(0, 30), ipady=10)
        
        # Separator
        tk.Frame(frame_derecho, bg=self.COLORES['acento'], height=1).pack(fill=tk.X, pady=(0, 30))
        
        # Botón Aceptar
        self.boton_aceptar = tk.Button(
            frame_derecho,
            text="INICIAR SESIÓN",
            command=self._aceptar,
            bg=self.COLORES['primario'],
            fg=self.COLORES['texto_claro'],
            font=('Arial', 12, 'bold'),
            border=0,
            relief=tk.FLAT,
            cursor='hand2',
            padx=20,
            pady=12,
            activebackground=self.COLORES['primario_hover'],
            activeforeground=self.COLORES['texto_claro']
        )
        self.boton_aceptar.pack(fill=tk.X, pady=(0, 10))
        
        # Botón Cancelar
        boton_cancelar = tk.Button(
            frame_derecho,
            text="CANCELAR",
            command=self._cancelar,
            bg=self.COLORES['fondo_gradiente_1'],
            fg=self.COLORES['texto_gris'],
            font=('Arial', 11, 'bold'),
            border=0,
            relief=tk.FLAT,
            cursor='hand2',
            padx=20,
            pady=10,
            activebackground=self.COLORES['fondo_gradiente_2'],
            activeforeground=self.COLORES['acento']
        )
        boton_cancelar.pack(fill=tk.X)
        
        # Información de credenciales
        info_frame = tk.Frame(frame_derecho, bg=self.COLORES['fondo_gradiente_1'])
        info_frame.pack(fill=tk.X, pady=(30, 0))
        
        info_titulo = tk.Label(
            info_frame,
            text="📋 Credenciales de Prueba:",
            font=('Arial', 10, 'bold'),
            bg=self.COLORES['fondo_gradiente_1'],
            fg=self.COLORES['acento']
        )
        info_titulo.pack(anchor=tk.W, pady=(10, 5))
        
        info_text = "Admin:\n  Usuario: admin\n  Contraseña: admin123\n\nVendedor:\n  Usuario: vendedor\n  Contraseña: vend123"
        info_label = tk.Label(
            info_frame,
            text=info_text,
            font=('Arial', 9),
            bg=self.COLORES['fondo_gradiente_1'],
            fg=self.COLORES['texto_gris'],
            justify=tk.LEFT
        )
        info_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Bind de teclas
        self.entrada_usuario.bind("<Return>", lambda e: self._aceptar())
        self.entrada_contraseña.bind("<Return>", lambda e: self._aceptar())
        
        # Efectos hover
        self.boton_aceptar.bind("<Enter>", self._boton_hover)
        self.boton_aceptar.bind("<Leave>", self._boton_normal)
    
    def _boton_hover(self, event):
        """Efecto hover del botón"""
        self.boton_aceptar.config(bg=self.COLORES['primario_hover'])
    
    def _boton_normal(self, event):
        """Vuelve a estado normal del botón"""
        self.boton_aceptar.config(bg=self.COLORES['primario'])
    
    def _aceptar(self):
        """Valida las credenciales e inicia sesión"""
        usuario = self.entrada_usuario.get().strip()
        contraseña = self.entrada_contraseña.get()
        
        if not usuario or not contraseña:
            messagebox.showwarning("Validación", "Por favor complete todos los campos")
            return
        
        usuario_autenticado = self.login_controller.autenticar(usuario, contraseña)
        
        if usuario_autenticado:
            self.resultado = usuario_autenticado
            self.ventana.destroy()
        else:
            messagebox.showerror("Error de Autenticación", 
                               "Usuario o contraseña incorrectos")
            self.entrada_contraseña.delete(0, tk.END)
            self.entrada_usuario.focus()
    
    def _cancelar(self):
        """Cierra la ventana sin autenticarse"""
        self.ventana.destroy()
    
    def _al_cerrar(self):
        """Manejador para el cierre de la ventana"""
        self.ventana.destroy()
    
    def obtener_resultado(self):
        """Retorna el usuario autenticado o None"""
        return self.resultado
    
    def obtener_controlador(self):
        """Retorna el controlador de login"""
        return self.login_controller
