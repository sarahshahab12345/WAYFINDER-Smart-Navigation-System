from pathlib import Path

source_path = Path('main.py')
output_path = Path('main_updated.py')

if not source_path.exists():
    raise FileNotFoundError('Place updater.py in the same folder as your existing main.py.')

code = source_path.read_text(encoding='utf-8')

visuals = r'''
# ================= WAYFINDER ILLUSTRATIONS =================

def draw_navigation_illustration(parent, width=270, height=145, bg=BG):
    canvas = tk.Canvas(
        parent, width=width, height=height, bg=bg, highlightthickness=0
    )

    canvas.create_oval(width - 145, 8, width - 12, 141,
                       fill='#CCFBF1', outline='')
    canvas.create_oval(width - 125, 22, width - 30, 117,
                       fill='#E6FFFA', outline='')

    canvas.create_polygon(
        25, 38, 83, 22, 132, 39, 132, 111, 82, 94, 25, 111,
        fill='#FFFFFF', outline='#A7DCD2', width=2
    )
    canvas.create_line(83, 22, 82, 94, fill='#A7DCD2', width=2)
    canvas.create_line(132, 39, 132, 111, fill='#A7DCD2', width=2)

    canvas.create_line(45, 88, 65, 69, 88, 76, 108, 52,
                       fill=BLUE, width=4, smooth=True, dash=(5, 3))
    canvas.create_oval(96, 34, 122, 60, fill=BLUE, outline='')
    canvas.create_polygon(101, 54, 117, 54, 109, 70, fill=BLUE, outline='')
    canvas.create_oval(104, 42, 114, 52, fill=WHITE, outline='')
    canvas.create_oval(37, 80, 53, 96, fill=GREEN, outline=WHITE, width=2)

    canvas.create_oval(157, 43, 165, 51, fill=GREEN, outline='')
    canvas.create_oval(184, 79, 192, 87, fill='#99D9CD', outline='')
    canvas.create_oval(153, 105, 159, 111, fill=BLUE, outline='')
    return canvas


'''

if 'def draw_navigation_illustration(' not in code:
    marker = '# ================= MAIN WINDOW ================='
    if marker not in code:
        raise ValueError('Could not find the MAIN WINDOW section in main.py.')
    code = code.replace(marker, visuals + marker, 1)

header_marker = '# ================= SEARCH CARD ================='
header_addition = '''
# Navigation illustration on the right side of the dashboard header
header.configure(height=145)
header.pack_propagate(False)

header_illustration = draw_navigation_illustration(
    header, width=270, height=135, bg=BG
)
header_illustration.place(relx=1.0, rely=0.5, anchor='e')

'''

if 'header_illustration = draw_navigation_illustration' not in code:
    if header_marker not in code:
        raise ValueError('Could not find the SEARCH CARD section in main.py.')
    code = code.replace(header_marker, header_addition + header_marker, 1)

welcome_marker = "welcome_content.place(relx=0.5, rely=0.5, anchor='center')"
if welcome_marker not in code:
    welcome_marker = 'welcome_content.place(relx=0.5, rely=0.5, anchor="center")'

welcome_addition = '''

welcome_illustration = draw_navigation_illustration(
    welcome_content, width=220, height=125, bg=SIDEBAR
)
welcome_illustration.configure(bg=SIDEBAR)
welcome_illustration.pack(pady=(0, 8))

'''

if 'welcome_illustration = draw_navigation_illustration' not in code:
    if welcome_marker not in code:
        raise ValueError('Could not find the welcome screen content section.')
    code = code.replace(welcome_marker, welcome_marker + welcome_addition, 1)

output_path.write_text(code, encoding='utf-8')
print(f'Updated file created: {output_path.resolve()}')
print('Run it with: python main_updated.py')

