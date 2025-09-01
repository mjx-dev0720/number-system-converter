import tkinter as tk
from tkinter import ttk, messagebox
import re


class NumberSystemConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Number System Converter")
        self.root.geometry("800x700")
        self.root.configure(bg="#f8f9fa")

        # Configure style
        self.style = ttk.Style()
        self.style.configure('TFrame', background='#f8f9fa')
        self.style.configure('TLabel', background='#f8f9fa', font=('Segoe UI', 10))
        self.style.configure('TButton', font=('Segoe UI', 10, 'bold'))
        self.style.configure('TCombobox', font=('Segoe UI', 9))

        # Create main container
        self.main_frame = ttk.Frame(root, padding="20")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # App header
        self.create_header()

        # Input section
        self.create_input_section()

        # Explanation section
        self.create_explanation_section()

        # Result section
        self.create_result_section()

        # History section
        self.create_history_section()

        # Initialize conversion history
        self.conversion_history = []

    def create_header(self):
        """Create the app header with title and description"""
        header_frame = ttk.Frame(self.main_frame)
        header_frame.pack(pady=(0, 20))

        title_label = tk.Label(header_frame,
                               text="📟 Number System Converter",
                               font=('Segoe UI', 24, 'bold'),
                               bg='#f8f9fa',
                               fg='#2c3e50')
        title_label.pack()

        desc_label = tk.Label(header_frame,
                              text="Convert between Binary, Octal, Decimal, and Hexadecimal number systems",
                              font=('Segoe UI', 12),
                              bg='#f8f9fa',
                              fg='#7f8c8d')
        desc_label.pack(pady=(5, 0))

    def create_input_section(self):
        """Create the input section with dropdowns and input field"""
        input_frame = ttk.Frame(self.main_frame)
        input_frame.pack(pady=10, fill=tk.X)

        # From dropdown
        ttk.Label(input_frame, text="Convert from:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.from_system = ttk.Combobox(input_frame,
                                        values=["Binary", "Octal", "Decimal", "Hexadecimal"],
                                        state="readonly",
                                        width=15)
        self.from_system.set("Decimal")
        self.from_system.grid(row=0, column=1, padx=5, pady=5)

        # To dropdown
        ttk.Label(input_frame, text="to:").grid(row=0, column=2, padx=(20, 5), pady=5, sticky=tk.W)
        self.to_system = ttk.Combobox(input_frame,
                                      values=["Binary", "Octal", "Decimal", "Hexadecimal"],
                                      state="readonly",
                                      width=15)
        self.to_system.set("Binary")
        self.to_system.grid(row=0, column=3, padx=5, pady=5)

        # Number input
        ttk.Label(input_frame, text="Enter number:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.number_input = ttk.Entry(input_frame, width=30, font=('Segoe UI', 10))
        self.number_input.grid(row=1, column=1, columnspan=3, padx=5, pady=5, sticky=tk.W + tk.E)

        # Convert button
        convert_btn = ttk.Button(input_frame, text="Convert", command=self.convert_number)
        convert_btn.grid(row=1, column=4, padx=10, pady=5)

        # Configure grid weights
        input_frame.columnconfigure(1, weight=1)
        input_frame.columnconfigure(3, weight=1)

    def create_explanation_section(self):
        """Create the explanation section"""
        explanation_frame = ttk.Frame(self.main_frame)
        explanation_frame.pack(pady=10, fill=tk.BOTH, expand=True)

        ttk.Label(explanation_frame, text="Conversion Steps:", font=('Segoe UI', 12, 'bold')).pack(anchor=tk.W)

        self.explanation_text = tk.Text(explanation_frame,
                                        height=10,
                                        width=70,
                                        font=('Consolas', 9),
                                        bg='#f0f0f0',
                                        fg='#2c3e50',
                                        relief=tk.SUNKEN,
                                        bd=1)
        scrollbar = ttk.Scrollbar(explanation_frame, orient=tk.VERTICAL, command=self.explanation_text.yview)
        self.explanation_text.configure(yscrollcommand=scrollbar.set)

        self.explanation_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def create_result_section(self):
        """Create the result display section"""
        result_frame = ttk.Frame(self.main_frame)
        result_frame.pack(pady=10, fill=tk.X)

        ttk.Label(result_frame, text="Result:", font=('Segoe UI', 12, 'bold')).pack(anchor=tk.W)

        result_display_frame = ttk.Frame(result_frame)
        result_display_frame.pack(fill=tk.X, pady=5)

        self.result_label = tk.Label(result_display_frame,
                                     text="",
                                     font=('Consolas', 14, 'bold'),
                                     bg='#e8f5e8',
                                     fg='#27ae60',
                                     relief=tk.SUNKEN,
                                     bd=1,
                                     padx=10,
                                     pady=10)
        self.result_label.pack(fill=tk.X)

    def create_history_section(self):
        """Create the conversion history section"""
        history_frame = ttk.Frame(self.main_frame)
        history_frame.pack(pady=10, fill=tk.BOTH, expand=True)

        ttk.Label(history_frame, text="Conversion History:", font=('Segoe UI', 12, 'bold')).pack(anchor=tk.W)

        # Create a frame for the history list and buttons
        history_content_frame = ttk.Frame(history_frame)
        history_content_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        # History listbox
        self.history_listbox = tk.Listbox(history_content_frame,
                                          height=6,
                                          font=('Consolas', 9),
                                          bg='#f0f0f0')
        scrollbar = ttk.Scrollbar(history_content_frame, orient=tk.VERTICAL, command=self.history_listbox.yview)
        self.history_listbox.configure(yscrollcommand=scrollbar.set)

        self.history_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Clear history button
        clear_btn = ttk.Button(history_frame, text="Clear History", command=self.clear_history)
        clear_btn.pack(pady=5)

    def validate_input(self, number, from_system):
        """Validate the input number based on the selected system"""
        if from_system == "Binary":
            if not re.match(r'^[01]+$', number):
                raise ValueError("Binary numbers can only contain 0 and 1")
        elif from_system == "Octal":
            if not re.match(r'^[0-7]+$', number):
                raise ValueError("Octal numbers can only contain digits 0-7")
        elif from_system == "Decimal":
            if not re.match(r'^\d+$', number):
                raise ValueError("Decimal numbers can only contain digits 0-9")
        elif from_system == "Hexadecimal":
            if not re.match(r'^[0-9A-Fa-f]+$', number):
                raise ValueError("Hexadecimal numbers can only contain digits 0-9 and A-F")

        return True

    def convert_number(self):
        """Main conversion function"""
        try:
            from_sys = self.from_system.get()
            to_sys = self.to_system.get()
            number = self.number_input.get().strip()

            if not number:
                messagebox.showerror("Error", "Please enter a number to convert")
                return

            # Validate input
            self.validate_input(number, from_sys)

            # Clear previous explanations
            self.explanation_text.delete(1.0, tk.END)

            # Convert to decimal first for intermediate conversion
            if from_sys == to_sys:
                result = number
                steps = f"Same system conversion: {number} ({from_sys}) = {result} ({to_sys})"
            else:
                # Convert to decimal first
                if from_sys != "Decimal":
                    decimal_value, steps_to_decimal = self.convert_to_decimal(number, from_sys)
                    self.explanation_text.insert(tk.END, f"Step 1: Convert {from_sys} to Decimal:\n")
                    self.explanation_text.insert(tk.END, steps_to_decimal + "\n\n")
                else:
                    decimal_value = int(number)
                    steps_to_decimal = f"Input is already in decimal: {number}"
                    self.explanation_text.insert(tk.END, steps_to_decimal + "\n\n")

                # Convert from decimal to target system
                if to_sys != "Decimal":
                    result, steps_from_decimal = self.convert_from_decimal(decimal_value, to_sys)
                    self.explanation_text.insert(tk.END, f"Step 2: Convert Decimal to {to_sys}:\n")
                    self.explanation_text.insert(tk.END, steps_from_decimal)
                else:
                    result = str(decimal_value)
                    steps_from_decimal = f"Target is decimal: {decimal_value}"
                    self.explanation_text.insert(tk.END, steps_from_decimal)

                steps = f"{number} ({from_sys}) → {decimal_value} (Decimal) → {result} ({to_sys})"

            # Display result
            self.result_label.config(text=f"{result}")

            # Add to history
            history_entry = f"{number} ({from_sys}) → {result} ({to_sys})"
            self.conversion_history.append(history_entry)
            self.history_listbox.insert(tk.END, history_entry)
            self.history_listbox.see(tk.END)

        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")

    def convert_to_decimal(self, number, from_system):
        """Convert from any system to decimal with step-by-step explanation"""
        steps = []
        decimal_value = 0

        if from_system == "Binary":
            steps.append(f"Binary: {number}")
            steps.append("Position values (right to left, starting at 0):")
            for i, digit in enumerate(reversed(number)):
                power = len(number) - 1 - i
                value = int(digit) * (2 ** power)
                steps.append(f"  {digit} × 2^{power} = {value}")
                decimal_value += value
            steps.append(f"Sum: {decimal_value}")

        elif from_system == "Octal":
            steps.append(f"Octal: {number}")
            steps.append("Position values (right to left, starting at 0):")
            for i, digit in enumerate(reversed(number)):
                power = len(number) - 1 - i
                value = int(digit) * (8 ** power)
                steps.append(f"  {digit} × 8^{power} = {value}")
                decimal_value += value
            steps.append(f"Sum: {decimal_value}")

        elif from_system == "Hexadecimal":
            steps.append(f"Hexadecimal: {number}")
            steps.append("Position values (right to left, starting at 0):")
            hex_digits = "0123456789ABCDEF"
            for i, char in enumerate(reversed(number.upper())):
                power = len(number) - 1 - i
                digit_value = hex_digits.index(char)
                value = digit_value * (16 ** power)
                steps.append(f"  {char} × 16^{power} = {value}")
                decimal_value += value
            steps.append(f"Sum: {decimal_value}")

        return decimal_value, "\n".join(steps)

    def convert_from_decimal(self, decimal_value, to_system):
        """Convert from decimal to target system with step-by-step explanation"""
        steps = []
        result = []

        if to_system == "Binary":
            steps.append(f"Converting {decimal_value} to binary:")
            steps.append("Divide by 2 and record remainders:")
            num = decimal_value
            while num > 0:
                remainder = num % 2
                steps.append(f"  {num} ÷ 2 = {num // 2} (remainder {remainder})")
                result.insert(0, str(remainder))
                num = num // 2
            binary_result = ''.join(result) if result else "0"
            steps.append(f"Read remainders in reverse: {binary_result}")

        elif to_system == "Octal":
            steps.append(f"Converting {decimal_value} to octal:")
            steps.append("Divide by 8 and record remainders:")
            num = decimal_value
            while num > 0:
                remainder = num % 8
                steps.append(f"  {num} ÷ 8 = {num // 8} (remainder {remainder})")
                result.insert(0, str(remainder))
                num = num // 8
            octal_result = ''.join(result) if result else "0"
            steps.append(f"Read remainders in reverse: {octal_result}")

        elif to_system == "Hexadecimal":
            steps.append(f"Converting {decimal_value} to hexadecimal:")
            steps.append("Divide by 16 and record remainders:")
            hex_digits = "0123456789ABCDEF"
            num = decimal_value
            while num > 0:
                remainder = num % 16
                steps.append(f"  {num} ÷ 16 = {num // 16} (remainder {hex_digits[remainder]})")
                result.insert(0, hex_digits[remainder])
                num = num // 16
            hex_result = ''.join(result) if result else "0"
            steps.append(f"Read remainders in reverse: {hex_result}")

        return (''.join(result) if result else "0"), "\n".join(steps)

    def clear_history(self):
        """Clear the conversion history"""
        self.history_listbox.delete(0, tk.END)
        self.conversion_history = []
        messagebox.showinfo("Info", "Conversion history cleared")


def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = NumberSystemConverter(root)
    root.mainloop()


if __name__ == "__main__":
    main()

