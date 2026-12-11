import tkinter as tk
from tkinter import messagebox

# ================== CHANGS INTO YOUR PASSWORD  ========
HASLO = "monika0603"   # ← CHANGS PASSWORD
# ======================================================

class FsocietyBlocker:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Windows is fucked by wosov . you have been fucked")
        self.root.attributes('-fullscreen', True)
        self.root.configure(bg='black')
        self.root.overrideredirect(True)      
        self.root.attributes('-topmost', True) 

        self.time_left = 3 * 3600 

        self.setup_ui()
        self.update_timer()

        self.root.bind("<Escape>", lambda e: None)
        self.root.bind("<Alt-F4>", lambda e: None)
        self.root.protocol("WM_DELETE_WINDOW", lambda: None)

        self.root.after(500, self.force_focus)

    def setup_ui(self):
        main_frame = tk.Frame(self.root, bg='black')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)

        # Lewa strona - fsociety ASCII
        left = tk.Frame(main_frame, bg='black')
        left.pack(side='left', fill='both', expand=True)

        fsociety_art = """
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
XX                                                                          XX
XX   MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMMMMMMMMssssssssssssssssssssssssssMMMMMMMMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMMMss'''                          '''ssMMMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMyy''                                    ''yyMMMMMMMMMMMM   XX
XX   MMMMMMMMyy''                                            ''yyMMMMMMMM   XX
XX   MMMMMy''                                                    ''yMMMMM   XX
XX   MMMy'                                                          'yMMM   XX
XX   Mh'                                                              'hM   XX
XX   -                                                                  -   XX
XX                                 wosov                                    XX
XX   ::                                                                ::   XX
XX   MMhh.        ..hhhhhh..                      ..hhhhhh..        .hhMM   XX
XX   MMMMMh   ..hhMMMMMMMMMMhh.                .hhMMMMMMMMMMhh..   hMMMMM   XX
XX   ---MMM .hMMMMdd:::dMMMMMMMhh..        ..hhMMMMMMMd:::ddMMMMh. MMM---   XX
XX   MMMMMM MMmm''      'mmMMMMMMMMyy.  .yyMMMMMMMMmm'      ''mmMM MMMMMM   XX
XX   ---mMM ''             'mmMMMMMMMM  MMMMMMMMmm'             '' MMm---   XX
XX   yyyym'    .              'mMMMMm'  'mMMMMm'              .    'myyyy   XX
XX   mm''    .y'     ..yyyyy..  ''''      ''''  ..yyyyy..     'y.    ''mm   XX
XX           MN    .sMMMMMMMMMss.   .    .   .ssMMMMMMMMMs.    NM           XX
XX           N`    MMMMMMMMMMMMMN   M    M   NMMMMMMMMMMMMM    `N           XX
XX            +  .sMNNNNNMMMMMN+   `N    N`   +NMMMMMNNNNNMs.  +            XX
XX              o+++     ++++Mo    M      M    oM++++     +++o              XX
XX                                oo      oo                                XX
XX           oM                 oo          oo                 Mo           XX
XX         oMMo                M              M                oMMo         XX
XX       +MMMM                 s              s                 MMMM+       XX
XX      +MMMMM+            +++NNNN+        +NNNN+++            +MMMMM+      XX
XX     +MMMMMMM+       ++NNMMMMMMMMN+    +NMMMMMMMMNN++       +MMMMMMM+     XX
XX     MMMMMMMMMNN+++NNMMMMMMMMMMMMMMNNNNMMMMMMMMMMMMMMNN+++NNMMMMMMMMM     XX
XX     yMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMy     XX
XX   m  yMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMy  m   XX
XX   MMm yMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMy mMM   XX
XX   MMMm .yyMMMMMMMMMMMMMMMM     MMMMMMMMMM     MMMMMMMMMMMMMMMMyy. mMMM   XX
XX   MMMMd   ''''hhhhh       odddo          obbbo        hhhh''''   dMMMM   XX
XX   MMMMMd             'hMMMMMMMMMMddddddMMMMMMMMMMh'             dMMMMM   XX
XX   MMMMMMd              'hMMMMMMMMMMMMMMMMMMMMMMh'              dMMMMMM   XX
XX   MMMMMMM-               ''ddMMMMMMMMMMMMMMdd''               -MMMMMMM   XX
XX   MMMMMMMM                   '::dddddddd::'                   MMMMMMMM   XX
XX   MMMMMMMM-                                                  -MMMMMMMM   XX
XX   MMMMMMMMM                                                  MMMMMMMMM   XX
XX   MMMMMMMMMy                                                yMMMMMMMMM   XX
XX   MMMMMMMMMMy.                                            .yMMMMMMMMMM   XX
XX   MMMMMMMMMMMMy.                                        .yMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMy.                                    .yMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMMMs.                                .sMMMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMMMMMss.           ....           .ssMMMMMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMMMMMMMNo         wosov          oNMMMMMMMMMMMMMMMMMMMM   XX
XX                                                                          XX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
"""

        art_label = tk.Label(left, text=fsociety_art, font=("Courier", 9), 
                           fg="#00ff41", bg="black", justify="left")
        art_label.pack(expand=True)

        # Prawa strona
        right = tk.Frame(main_frame, bg='black')
        right.pack(side='right', fill='both', expand=True)

        tk.Label(right, text="Windows is blocked", 
                font=("Courier", 52, "bold"), fg="#ff0000", bg="black").pack(pady=30)

        self.entry = tk.Entry(right, font=("Courier", 28), width=30, show="*", 
                            bg="#0a0a0a", fg="#00ff41", insertbackground="#00ff41", 
                            justify="center")
        self.entry.pack(pady=30)
        self.entry.focus_force()
        self.entry.bind("<Return>", lambda e: self.check_password())

        btn = tk.Button(right, text="CHECK", font=("Courier", 28, "bold"), 
                       bg="#000000", fg="#00ff41", activebackground="#00ff41", 
                       activeforeground="#000", command=self.check_password, 
                       width=15, height=2)
        btn.pack(pady=20)

        self.timer_label = tk.Label(right, text="03:30:00", 
                                  font=("Courier", 60, "bold"), fg="#00ff41", bg="black")
        self.timer_label.pack(pady=40)

        tk.Label(right, text="fsociety • by @wosov", 
                font=("Courier", 20), fg="#555555", bg="black").pack(side='bottom', pady=30)

    def update_timer(self):
        hours = self.time_left // 3600
        minutes = (self.time_left % 3600) // 60
        seconds = self.time_left % 60

        self.timer_label.config(text=f"{hours:02d}:{minutes:02d}:{seconds:02d}")
        
        if self.time_left > 0:
            self.time_left -= 1
            self.root.after(1000, self.update_timer)

    def check_password(self):
        if self.entry.get() == HASLO:
            messagebox.showinfo("right goodboy/girl", "✅ im proud of uu goodgirl/boy.")
            self.root.destroy()
        else:
            messagebox.showerror("wrong lol dont try", "❌ u cant bitch , u fuckedd dont tryy")

    def force_focus(self):
        self.root.focus_force()
        self.entry.focus_force()
        self.root.after(300, self.force_focus)

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = FsocietyBlocker()
    app.run()
