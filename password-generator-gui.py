"""password-generator-gui: A modern GUI for the password generator tool."""

import customtkinter as ctk
import engine
import datetime
import tkinter.messagebox as messagebox
import pyperclip


class PasswordGeneratorGUI(ctk.CTk):
    """Main GUI application class for password generation."""

    def __init__(self):
        """Initialize the password generator GUI."""
        super().__init__()

        self.title("Password Generator")
        self.geometry("500x650")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        # --- Layout Configuration ---
        self.grid_columnconfigure(0, weight=1)

        # --- Title ---
        self.title_label = ctk.CTkLabel(
            self, text="Password Generator",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.title_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        # --- Style Selection ---
        self.style_frame = ctk.CTkFrame(self)
        self.style_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.style_frame.grid_columnconfigure(0, weight=1)

        self.style_label = ctk.CTkLabel(self.style_frame, text="Password Style:")
        self.style_label.grid(row=0, column=0, padx=10, pady=(10, 5), sticky="w")

        self.style_option = ctk.CTkOptionMenu(
            self.style_frame,
            values=["random", "passphrase", "sentence"],
            command=self.update_inputs_visibility
        )
        self.style_option.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="ew")
        self.style_option.set("passphrase")

        # --- Inputs Frame ---
        self.inputs_frame = ctk.CTkFrame(self)
        self.inputs_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        self.inputs_frame.grid_columnconfigure((0, 1), weight=1)

        # Number of passwords
        self.num_label = ctk.CTkLabel(self.inputs_frame, text="Quantity:")
        self.num_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.num_entry = ctk.CTkEntry(self.inputs_frame)
        self.num_entry.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        self.num_entry.insert(0, "1")

        # Length (Random mode)
        self.length_label = ctk.CTkLabel(self.inputs_frame, text="Length:")
        self.length_label.grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.length_entry = ctk.CTkEntry(self.inputs_frame)
        self.length_entry.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        self.length_entry.insert(0, "16")

        # Words (Passphrase/Sentence mode)
        self.words_label = ctk.CTkLabel(self.inputs_frame, text="Words:")
        self.words_label.grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.words_entry = ctk.CTkEntry(self.inputs_frame)
        self.words_entry.grid(row=2, column=1, padx=10, pady=5, sticky="ew")
        self.words_entry.insert(0, "4")

        # --- Options Frame (Switches) ---
        self.options_frame = ctk.CTkFrame(self)
        self.options_frame.grid(row=3, column=0, padx=20, pady=10, sticky="ew")
        self.options_frame.grid_columnconfigure((0, 1), weight=1)

        self.cap_switch = ctk.CTkSwitch(
            self.options_frame, text="Capitalize",
            command=self.update_inputs_visibility
        )
        self.cap_switch.grid(row=0, column=0, padx=10, pady=10)

        self.leet_switch = ctk.CTkSwitch(
            self.options_frame, text="Leetspeak",
            command=self.update_inputs_visibility
        )
        self.leet_switch.grid(row=0, column=1, padx=10, pady=10)

        # --- Results Area ---
        self.results_text = ctk.CTkTextbox(self, font=("monospace", 14))
        self.results_text.grid(row=4, column=0, padx=20, pady=10, sticky="nsew")
        self.grid_rowconfigure(4, weight=1)

        # --- Buttons Frame ---
        self.buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.buttons_frame.grid(row=5, column=0, padx=20, pady=(0, 20), sticky="ew")
        self.buttons_frame.grid_columnconfigure((0, 1, 2), weight=1)

        self.gen_button = ctk.CTkButton(
            self.buttons_frame, text="Generate",
            command=self.generate_passwords
        )
        self.gen_button.grid(row=0, column=0, padx=5, pady=5, sticky="ew")

        self.copy_button = ctk.CTkButton(
            self.buttons_frame, text="Copy All",
            command=self.copy_all, fg_color="gray"
        )
        self.copy_button.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        self.save_button = ctk.CTkButton(
            self.buttons_frame, text="Save",
            command=self.save_to_file, fg_color="gray"
        )
        self.save_button.grid(row=0, column=2, padx=5, pady=5, sticky="ew")

        # Initialize visibility
        self.update_inputs_visibility()

    def update_inputs_visibility(self, *args):
        """Update UI element visibility based on selected password style."""
        style = self.style_option.get()

        # Hide everything first to reset
        self.length_label.grid_forget()
        self.length_entry.grid_forget()
        self.words_label.grid_forget()
        self.words_entry.grid_forget()
        self.cap_switch.grid_forget()
        self.leet_switch.grid_forget()

        if style == "random":
            self.length_label.grid(row=1, column=0, padx=10, pady=5, sticky="w")
            self.length_entry.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        elif style == "passphrase":
            self.words_label.grid(row=2, column=0, padx=10, pady=5, sticky="w")
            self.words_entry.grid(row=2, column=1, padx=10, pady=5, sticky="ew")
            self.cap_switch.grid(row=0, column=0, padx=10, pady=10)
        elif style == "sentence":
            self.words_label.grid(row=2, column=0, padx=10, pady=5, sticky="w")
            self.words_entry.grid(row=2, column=1, padx=10, pady=5, sticky="ew")
            self.leet_switch.grid(row=0, column=1, padx=10, pady=10)

    def generate_passwords(self):
        """Generate passwords based on user inputs."""
        try:
            style = self.style_option.get()
            num = int(self.num_entry.get())
            if num <= 0:
                raise ValueError("Quantity must be > 0")

            if style == "random":
                length = int(self.length_entry.get())
                if length <= 0:
                    raise ValueError("Length must be > 0")
                passwords = [engine.generate_password(length) for _ in range(num)]
            elif style == "passphrase":
                words = int(self.words_entry.get())
                if words <= 0:
                    raise ValueError("Words must be > 0")
                capitalize = self.cap_switch.get() == 1
                passwords = [
                    engine.generate_passphrase(words, randomize_caps=capitalize)
                    for _ in range(num)
                ]
            elif style == "sentence":
                words = int(self.words_entry.get())
                if words <= 0:
                    raise ValueError("Words must be > 0")
                leetspeak = self.leet_switch.get() == 1
                passwords = [
                    engine.generate_sentence_mode(words, use_leetspeak=leetspeak)
                    for _ in range(num)
                ]

            self.current_passwords = passwords
            self.results_text.delete("1.0", "end")
            for i, pwd in enumerate(passwords, 1):
                self.results_text.insert("end", f"{i}: {pwd}\n")

        except ValueError as e:
            messagebox.showerror("Input Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")

    def copy_all(self):
        """Copy all generated passwords to clipboard."""
        if hasattr(self, 'current_passwords') and self.current_passwords:
            text_to_copy = "\n".join(self.current_passwords)
            pyperclip.copy(text_to_copy)
            messagebox.showinfo("Copied", "All passwords copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No passwords to copy. Generate some first!")

    def save_to_file(self):
        """Save generated passwords to a file."""
        if hasattr(self, 'current_passwords') and self.current_passwords:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file_name = "gui_passwords.txt"
            saved_path = engine.save_passwords(self.current_passwords, file_name, timestamp)
            if saved_path:
                messagebox.showinfo("Saved", f"Passwords saved to:\n{saved_path}")
            else:
                messagebox.showerror("Error", "Failed to save passwords.")
        else:
            messagebox.showwarning("Warning", "No passwords to save. Generate some first!")


if __name__ == "__main__":
    app = PasswordGeneratorGUI()
    app.mainloop()
