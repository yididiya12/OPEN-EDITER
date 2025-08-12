import tkinter as tk
from tkinter import font, messagebox
import math

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Scientific Calculator")
        self.root.geometry("600x850")
        self.root.configure(bg='#2e2e3a')
        
        # Calculator state
        self.angle_mode = 'DEG'
        self.memory = 0
        self.history = []
        self.current_mode = 'Scientific'
        
        # Color scheme
        self.bg_color = '#2e2e3a'
        self.entry_bg = '#3c3c4e'
        self.entry_fg = '#ffffff'
        self.button_bg = '#4b4b5b'
        self.button_fg = '#ffffff'
        self.operator_bg = '#6d5de8'
        self.function_bg = '#01b995'
        self.clear_bg = '#ff7776'
        self.equals_bg = '#56fd5d'
        self.memory_bg = '#8e44ad'
        self.mode_bg = '#3c3c4e'
        self.panel_bg = '#3c3c4e'
        self.menu_bg = '#2e2e3a'
        self.menu_fg = '#ffffff'
        
        # Fonts
        self.entry_font = font.Font(family='Helvetica', size=26, weight='bold')
        self.button_font = font.Font(family='Helvetica', size=14)
        self.mode_font = font.Font(family='Helvetica', size=10)
        self.panel_font = font.Font(family='Helvetica', size=9)
        self.menu_font = font.Font(family='Helvetica', size=12)
        
        self.create_widgets()
        self.bind_keys()
        
    def create_widgets(self):
        # Menu Bar
        self.menu_bar = tk.Menu(self.root, bg=self.menu_bg, fg=self.menu_fg)
        self.root.config(menu=self.menu_bar)
        
        # Mode menu
        mode_menu = tk.Menu(self.menu_bar, tearoff=0, bg=self.menu_bg, fg=self.menu_fg)
        mode_menu.add_command(label="Standard", command=lambda: self.set_mode('Standard'))
        mode_menu.add_command(label="Scientific", command=lambda: self.set_mode('Scientific'))
        mode_menu.add_command(label="Graphing", command=lambda: self.set_mode('Graphing'))
        self.menu_bar.add_cascade(label="Mode", menu=mode_menu)
        
        # Conversion menu
        conv_menu = tk.Menu(self.menu_bar, tearoff=0, bg=self.menu_bg, fg=self.menu_fg)
        conv_menu.add_command(label="Currency", command=self.currency_converter)
        conv_menu.add_command(label="Volume", command=self.volume_converter)
        conv_menu.add_command(label="Length", command=self.length_converter)
        conv_menu.add_command(label="Area", command=self.area_converter)
        conv_menu.add_command(label="Temperature", command=self.temperature_converter)
        self.menu_bar.add_cascade(label="Conversions", menu=conv_menu)
        
        # Top panels frame
        top_frame = tk.Frame(self.root, bg=self.bg_color)
        top_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Memory panel
        self.memory_panel = tk.Label(top_frame, text="Memory", font=self.button_font,
                                    bg=self.memory_bg, fg='white', padx=10, pady=5)
        self.memory_panel.pack(fill=tk.X)
        self.memory_panel.bind("<Button-1>", lambda e: self.toggle_panel('memory'))
        
        self.memory_content = tk.Frame(top_frame, bg=self.panel_bg)
        memory_buttons = [
            ('MS', self.memory_store),
            ('MR', self.memory_recall),
            ('M+', self.memory_add),
            ('M-', self.memory_subtract),
            ('MC', self.memory_clear)
        ]
        for text, cmd in memory_buttons:
            tk.Button(self.memory_content, text=text, font=self.button_font,
                     bg=self.memory_bg, fg='white', bd=0, command=cmd).pack(side=tk.LEFT, padx=2)
        
        # Units panel
        self.units_panel = tk.Label(top_frame, text="Units", font=self.button_font,
                                   bg=self.function_bg, fg='white', padx=10, pady=5)
        self.units_panel.pack(fill=tk.X, pady=(5,0))
        self.units_panel.bind("<Button-1>", lambda e: self.toggle_panel('units'))
        
        self.units_content = tk.Frame(top_frame, bg=self.panel_bg)
        unit_conversions = [
            ('°F→°C', self.f_to_c), ('°C→°F', self.c_to_f),
            ('in→cm', self.in_to_cm), ('cm→in', self.cm_to_in),
            ('mi→km', self.mi_to_km), ('km→mi', self.km_to_mi),
            ('lb→kg', self.lb_to_kg), ('kg→lb', self.kg_to_lb)
        ]
        for i in range(0, len(unit_conversions), 4):
            row = tk.Frame(self.units_content, bg=self.panel_bg)
            row.pack(fill=tk.X)
            for text, cmd in unit_conversions[i:i+4]:
                tk.Button(row, text=text, font=self.panel_font,
                         bg=self.function_bg, fg='white', bd=0, command=cmd).pack(side=tk.LEFT, padx=2)
        
        # Trigonometry panel
        self.trig_panel = tk.Label(top_frame, text="Trigonometry", font=self.button_font,
                                  bg=self.operator_bg, fg='white', padx=10, pady=5)
        self.trig_panel.pack(fill=tk.X, pady=(5,0))
        self.trig_panel.bind("<Button-1>", lambda e: self.toggle_panel('trig'))
        
        self.trig_content = tk.Frame(top_frame, bg=self.panel_bg)
        trig_functions = [
            ('sin', 'sin('), ('cos', 'cos('), ('tan', 'tan('),
            ('asin', 'asin('), ('acos', 'acos('), ('atan', 'atan('),
            ('sinh', 'sinh('), ('cosh', 'cosh('), ('tanh', 'tanh(')
        ]
        for i in range(0, len(trig_functions), 3):
            row = tk.Frame(self.trig_content, bg=self.panel_bg)
            row.pack(fill=tk.X)
            for text, func in trig_functions[i:i+3]:
                tk.Button(row, text=text, font=self.panel_font,
                         bg=self.operator_bg, fg='white', bd=0,
                         command=lambda f=func: self.insert_function(f)).pack(side=tk.LEFT, padx=2)
        
        # Mode display
        self.mode_frame = tk.Frame(self.root, bg=self.mode_bg)
        self.mode_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(self.mode_frame, text="Mode:", font=self.mode_font,
                bg=self.mode_bg, fg='#aaaaaa').pack(side=tk.LEFT, padx=5)
        
        self.angle_btn = tk.Button(self.mode_frame, text=self.angle_mode, font=self.mode_font,
                                 bg=self.mode_bg, fg='white', bd=0,
                                 command=self.toggle_angle_mode)
        self.angle_btn.pack(side=tk.LEFT, padx=2)
        
        self.mode_btn = tk.Button(self.mode_frame, text="%", font=self.mode_font,
                                 bg=self.mode_bg, fg='white', bd=0,
                                 command=self.show_mode_menu)
        self.mode_btn.pack(side=tk.LEFT, padx=2)
        
        # Entry field
        self.entry_var = tk.StringVar()
        self.entry = tk.Entry(self.root, textvariable=self.entry_var, font=self.entry_font,
                            bg=self.entry_bg, fg=self.entry_fg, bd=0, insertbackground='white',
                            justify='right')
        self.entry.pack(fill=tk.X, padx=10, pady=5, ipady=10)
        
        # Calculator buttons
        self.button_frame = tk.Frame(self.root, bg=self.bg_color)
        self.button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.create_buttons()
        
        # Initially hide all panels
        self.hide_all_panels()
        
    def create_buttons(self):
        buttons = [
            ('7', '8', '9', '/', 'C'),
            ('4', '5', '6', '*', '('),
            ('1', '2', '3', '-', ')'),
            ('0', '.', '=', '+', '⌫'),
            ('π', 'e', 'x²', '√', '^'),
            ('log', 'ln', '10^x', 'e^x', '!'),
            ('(', ')', 'RAD', 'DEG', '±')
        ]
        
        for row in buttons:
            row_frame = tk.Frame(self.button_frame, bg=self.bg_color)
            row_frame.pack(fill=tk.BOTH, expand=True)
            for btn_text in row:
                self.create_button(row_frame, btn_text)
    
    def create_button(self, frame, text):
        color = self.button_bg
        if text in '+-*/^':
            color = self.operator_bg
        elif text in ('sin', 'cos', 'tan', 'π', 'e', 'log', 'ln', '10^x', 'e^x', '√', 'x²', '!'):
            color = self.function_bg
        elif text == 'C':
            color = self.clear_bg
        elif text == '=':
            color = self.equals_bg
        elif text in ('RAD', 'DEG'):
            color = self.mode_bg
        
        btn = tk.Button(frame, text=text, font=self.button_font, bg=color,
                       fg=self.button_fg, bd=0, command=lambda t=text: self.on_button_click(t))
        btn.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=2, pady=2)
        
        # Hover effect
        btn.bind("<Enter>", lambda e, b=btn: b.config(bg='#7f8c8d'))
        btn.bind("<Leave>", lambda e, b=btn, c=color: b.config(bg=c))
    
    def toggle_panel(self, panel):
        if panel == 'memory':
            if self.memory_content.winfo_ismapped():
                self.memory_content.pack_forget()
            else:
                self.hide_all_panels()
                self.memory_content.pack(fill=tk.X)
        elif panel == 'units':
            if self.units_content.winfo_ismapped():
                self.units_content.pack_forget()
            else:
                self.hide_all_panels()
                self.units_content.pack(fill=tk.X)
        elif panel == 'trig':
            if self.trig_content.winfo_ismapped():
                self.trig_content.pack_forget()
            else:
                self.hide_all_panels()
                self.trig_content.pack(fill=tk.X)
    
    def hide_all_panels(self):
        self.memory_content.pack_forget()
        self.units_content.pack_forget()
        self.trig_content.pack_forget()
    
    def on_button_click(self, char):
        current = self.entry_var.get()
        
        try:
            if char == 'C':
                self.clear()
            elif char == '⌫':
                self.backspace()
            elif char == '=':
                self.calculate()
            elif char == '√':
                self.entry_var.set(current + 'sqrt(')
            elif char == 'x²':
                self.entry_var.set(current + '**2')
            elif char == '^':
                self.entry_var.set(current + '**')
            elif char == 'π':
                self.entry_var.set(current + 'pi')
            elif char == 'e':
                self.entry_var.set(current + 'e')
            elif char == 'e^x':
                self.entry_var.set(current + 'exp(')
            elif char == '10^x':
                self.entry_var.set(current + '10**(')
            elif char == '!':
                self.entry_var.set(current + '!')
            elif char == 'RAD':
                self.angle_mode = 'RAD'
                self.angle_btn.config(text='RAD')
            elif char == 'DEG':
                self.angle_mode = 'DEG'
                self.angle_btn.config(text='DEG')
            elif char == '±':
                if current.startswith('-'):
                    self.entry_var.set(current[1:])
                else:
                    self.entry_var.set('-' + current)
            else:
                self.entry_var.set(current + char)
        except:
            self.entry_var.set("Error")
    
    def insert_function(self, func):
        current = self.entry_var.get()
        self.entry_var.set(current + func)
    
    def calculate(self):
        try:
            expression = self.entry_var.get()
            expression = expression.replace('^', '**')
            
            # Handle factorial
            if '!' in expression:
                parts = expression.split('!')
                if len(parts) == 2 and parts[1] == '':
                    num = float(parts[0])
                    if num.is_integer() and num >= 0:
                        result = math.factorial(int(num))
                        self.entry_var.set(str(result))
                        self.add_to_history(f"{expression} = {result}")
                        return
            
            safe_dict = {
                'sqrt': math.sqrt,
                'log': math.log,
                'log10': math.log10,
                'sin': lambda x: math.sin(math.radians(x)) if self.angle_mode == 'DEG' else math.sin(x),
                'cos': lambda x: math.cos(math.radians(x)) if self.angle_mode == 'DEG' else math.cos(x),
                'tan': lambda x: math.tan(math.radians(x)) if self.angle_mode == 'DEG' else math.tan(x),
                'asin': lambda x: math.degrees(math.asin(x)) if self.angle_mode == 'DEG' else math.asin(x),
                'acos': lambda x: math.degrees(math.acos(x)) if self.angle_mode == 'DEG' else math.acos(x),
                'atan': lambda x: math.degrees(math.atan(x)) if self.angle_mode == 'DEG' else math.atan(x),
                'sinh': math.sinh,
                'cosh': math.cosh,
                'tanh': math.tanh,
                'exp': math.exp,
                'pi': math.pi,
                'e': math.e,
                '__builtins__': {}
            }
            
            result = eval(expression, safe_dict)
            self.entry_var.set(str(round(result, 10)))
            self.add_to_history(f"{expression} = {result}")
        except Exception as e:
            self.entry_var.set("Error")
    
    def clear(self):
        self.entry_var.set("")
    
    def backspace(self):
        current = self.entry_var.get()
        self.entry_var.set(current[:-1])
    
    def add_to_history(self, entry):
        self.history.insert(0, entry)
        if len(self.history) > 10:
            self.history.pop()
    
    def toggle_angle_mode(self):
        self.angle_mode = 'RAD' if self.angle_mode == 'DEG' else 'DEG'
        self.angle_btn.config(text=self.angle_mode)
    
    def show_mode_menu(self):
        menu = tk.Menu(self.root, tearoff=0, bg=self.menu_bg, fg=self.menu_fg)
        menu.add_command(label="Standard", command=lambda: self.set_mode('Standard'))
        menu.add_command(label="Scientific", command=lambda: self.set_mode('Scientific'))
        menu.add_command(label="Graphing", command=lambda: self.set_mode('Graphing'))
        try:
            menu.tk_popup(self.mode_btn.winfo_rootx(), 
                         self.mode_btn.winfo_rooty() + self.mode_btn.winfo_height())
        finally:
            menu.grab_release()
    
    def set_mode(self, mode):
        self.current_mode = mode
        # Add mode-specific functionality here
    
    # Memory functions
    def memory_store(self):
        try:
            self.memory = float(self.entry_var.get())
        except:
            self.entry_var.set("Error")
    
    def memory_recall(self):
        self.entry_var.set(str(self.memory))
    
    def memory_add(self):
        try:
            self.memory += float(self.entry_var.get())
        except:
            self.entry_var.set("Error")
    
    def memory_subtract(self):
        try:
            self.memory -= float(self.entry_var.get())
        except:
            self.entry_var.set("Error")
    
    def memory_clear(self):
        self.memory = 0
    
    # Unit conversion functions
    def f_to_c(self):
        self.convert_units(lambda f: (f - 32) * 5 / 9, "°F", "°C")
    
    def c_to_f(self):
        self.convert_units(lambda c: (c * 9 / 5) + 32, "°C", "°F")
    
    def in_to_cm(self):
        self.convert_units(lambda i: i * 2.54, "in", "cm")
    
    def cm_to_in(self):
        self.convert_units(lambda c: c / 2.54, "cm", "in")
    
    def mi_to_km(self):
        self.convert_units(lambda m: m * 1.60934, "mi", "km")
    
    def km_to_mi(self):
        self.convert_units(lambda k: k / 1.60934, "km", "mi")
    
    def lb_to_kg(self):
        self.convert_units(lambda lb: lb * 0.453592, "lb", "kg")
    
    def kg_to_lb(self):
        self.convert_units(lambda kg: kg / 0.453592, "kg", "lb")
    
    def convert_units(self, func, from_unit, to_unit):
        try:
            value = float(self.entry_var.get())
            result = round(func(value), 4)
            self.entry_var.set(str(result))
            self.add_to_history(f"{value}{from_unit} = {result}{to_unit}")
        except:
            self.entry_var.set("Error")
    
    # Conversion menu functions (stubs)
    def currency_converter(self):
        messagebox.showinfo("Info", "Currency converter will be implemented here")
    
    def volume_converter(self):
        messagebox.showinfo("Info", "Volume converter will be implemented here")
    
    def length_converter(self):
        messagebox.showinfo("Info", "Length converter will be implemented here")
    
    def area_converter(self):
        messagebox.showinfo("Info", "Area converter will be implemented here")
    
    def temperature_converter(self):
        messagebox.showinfo("Info", "Temperature converter will be implemented here")
    
    def bind_keys(self):
        self.root.bind('<Return>', lambda e: self.calculate())
        self.root.bind('<Escape>', lambda e: self.clear())
        self.root.bind('<BackSpace>', lambda e: self.backspace())
        self.root.bind('<Key>', self.key_press)
    
    def key_press(self, event):
        key = event.char
        if key in '0123456789+-*/().':
            self.entry_var.set(self.entry_var.get() + key)

if __name__ == "__main__":
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()