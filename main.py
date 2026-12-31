import tkinter as tk
from tkinter import messagebox, ttk, simpledialog

from nearby_places import find_nearby_places
from navigation import calculate_route
from map_view import create_map
import database


# ================= TEAL THEME COLORS =================

BG = "#E0F5F1"
SIDEBAR = "#0F766E"
SIDEBAR_HOVER = "#115E59"
BLUE = "#0F766E"
BLUE_DARK = "#115E59"
LIGHT_BLUE = "#CCFBF1"
GREEN = "#16A36A"
LIGHT_GREEN = "#D1FAE5"
WHITE = "#FFFFFF"
TEXT = "#134E4A"
GRAY = "#647C78"
BORDER = "#D5EAE5"
RED = "#DC5252"
INPUT_BG = "#F7FFFD"
DELETE_BG = "#FEE2E2"



# ================= WAYFINDER ILLUSTRATIONS =================

def draw_navigation_illustration(parent, width=270, height=145, bg=BG):

    canvas = tk.Canvas(
        parent,
        width=width * 1.3,
        height=height * 1.5,
        bg=bg,
        highlightthickness=0
    )

    canvas.create_oval(
        width - 145, 8, width - 12, 141,
        fill='#CCFBF1', outline=''
    )

    canvas.create_oval(
        width - 125, 22, width - 30, 117,
        fill='#E6FFFA', outline=''
    )

    canvas.create_polygon(
        25, 38, 83, 22, 132, 39, 132, 111, 82, 94, 25, 111,
        fill='#FFFFFF', outline='#A7DCD2', width=2
    )

    canvas.create_line(
        83, 22, 82, 94,
        fill='#A7DCD2', width=2
    )

    canvas.create_line(
        132, 39, 132, 111,
        fill='#A7DCD2', width=2
    )

    canvas.create_line(
        45, 88, 65, 69, 88, 76, 108, 52,
        fill=BLUE, width=4, smooth=True, dash=(5, 3)
    )

    canvas.create_oval(96, 34, 122, 60, fill=BLUE, outline='')

    canvas.create_polygon(
        101, 54, 117, 54, 109, 70,
        fill=BLUE, outline=''
    )

    canvas.create_oval(104, 42, 114, 52, fill=WHITE, outline='')

    canvas.create_oval(
        37, 80, 53, 96,
        fill=GREEN, outline=WHITE, width=2
    )

    canvas.create_oval(157, 43, 165, 51, fill=GREEN, outline='')
    canvas.create_oval(184, 79, 192, 87, fill='#99D9CD', outline='')
    canvas.create_oval(153, 105, 159, 111, fill=BLUE, outline='')

    # Increase illustration size by 30%
    canvas.scale("all", 0, 0, 1.3, 1.3)

    return canvas


# ================= MAIN WINDOW =================

root = tk.Tk()
root.title("WAYFINDER | Smart Navigation")
root.state("zoomed")
root.configure(bg=BG)

current_route = None


# ================= HELPER FUNCTIONS =================

def create_button(parent, text, command, bg, fg, padx=18, pady=8):
    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Segoe UI", 10, "bold"),
        bg=bg,
        fg=fg,
        activebackground=bg,
        activeforeground=fg,
        relief="flat",
        bd=0,
        padx=padx,
        pady=pady,
        cursor="hand2"
    )


# ================= ROUTE FUNCTION =================

def find_route():
    global current_route

    start = start_entry.get().strip()
    destination = destination_entry.get().strip()

    if not start or not destination:
        messagebox.showwarning(
            "Missing Information",
            "Please enter both starting location and destination."
        )
        return

    status_label.config(text="Searching for your route...", fg=BLUE)
    root.update_idletasks()

    try:
        result = calculate_route(start, destination)
    except Exception as error:
        print("Route error:", error)
        result = None

    if result is None:
        current_route = None
        status_label.config(
            text="Unable to find route. Please try again.",
            fg=RED
        )
        messagebox.showerror(
            "Route Error",
            "Unable to find the route.\n"
            "Check your internet connection or location names."
        )
        return

    current_route = result

    try:
        database.add_history(start, destination)
    except Exception as error:
        print("History save error:", error)

    distance_value.config(text=f'{result["distance"]} km')
    time_value.config(text=f'{result["duration"]} min')

    start_result.config(
        text="Starting Address: " + result["start"]["name"]
    )
    destination_result.config(
        text="Destination Address: " + result["destination"]["name"]
    )

    status_label.config(
        text="✓  Route found successfully!",
        fg=GREEN
    )


# ================= VIEW MAP =================

def view_map():
    if current_route is None:
        messagebox.showwarning(
            "No Route Available",
            "Please find a route first."
        )
        return

    try:
        create_map(current_route)
        status_label.config(
            text="✓ Interactive map opened successfully!",
            fg=GREEN
        )
    except Exception as error:
        messagebox.showerror(
            "Map Error",
            f"Unable to open map.\n{error}"
        )


# ================= NEARBY PLACES =================

def find_nearby():
    if current_route is None:
        messagebox.showwarning(
            "No Location Available",
            "Please find a route first."
        )
        return

    category = nearby_category.get()
    latitude = current_route["start"]["latitude"]
    longitude = current_route["start"]["longitude"]

    status_label.config(text="Searching for nearby places...", fg=BLUE)
    root.update_idletasks()

    try:
        places = find_nearby_places(latitude, longitude, category)
    except Exception as error:
        print("Nearby places error:", error)
        places = None

    if places is None:
        status_label.config(
            text="Unable to search nearby places.",
            fg=RED
        )
        messagebox.showerror(
            "Search Error",
            "Unable to connect to OpenStreetMap. Please try again."
        )
        return

    if not places:
        status_label.config(text="No nearby places found.", fg=RED)
        messagebox.showinfo(
            "No Results",
            f"No {category.lower()} found within 3 km."
        )
        return

    try:
        create_map(current_route, places)
        status_label.config(
            text=f"✓ Found {len(places)} nearby {category.lower()}!",
            fg=GREEN
        )
    except Exception as error:
        messagebox.showerror(
            "Map Error",
            f"Unable to display nearby places.\n{error}"
        )


# ================= FAVOURITES =================

def save_favourite():
    destination = destination_entry.get().strip()

    if not destination:
        messagebox.showwarning(
            "Warning",
            "Please enter a destination first."
        )
        return

    try:
        database.add_favourite(destination, destination)
        messagebox.showinfo(
            "Success",
            "Location saved to your favourites!"
        )
    except Exception as error:
        messagebox.showerror(
            "Database Error",
            f"Unable to save favourite.\n{error}"
        )


def show_favourites():
    window = tk.Toplevel(root)
    window.title("Favourite Places")
    window.geometry("480x430")
    window.configure(bg=BG)

    tk.Label(
        window,
        text="★  My Favourite Places",
        font=("Segoe UI", 19, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(anchor="w", padx=25, pady=(20, 12))

    list_frame = tk.Frame(window, bg=BG)
    list_frame.pack(fill="both", expand=True)

    def refresh_favourites():
        for widget in list_frame.winfo_children():
            widget.destroy()

        records = database.get_favourites()

        if not records:
            tk.Label(
                list_frame,
                text="No favourite locations saved yet.",
                font=("Segoe UI", 11),
                bg=BG,
                fg=GRAY
            ).pack(pady=30)
            return

        for record in records:
            card = tk.Frame(list_frame, bg=WHITE, padx=15, pady=12)
            card.pack(fill="x", padx=25, pady=5)

            row = tk.Frame(card, bg=WHITE)
            row.pack(fill="x")

            tk.Label(
                row,
                text="📍  " + record[1],
                font=("Segoe UI", 11, "bold"),
                bg=WHITE,
                fg=TEXT,
                wraplength=330,
                justify="left"
            ).pack(side="left", fill="x", expand=True)

            tk.Button(
                row,
                text="×",
                command=lambda item_id=record[0]: delete_favourite(item_id),
                font=("Segoe UI", 16, "bold"),
                bg=DELETE_BG,
                fg=RED,
                activebackground=RED,
                activeforeground=WHITE,
                relief="flat",
                bd=0,
                width=2,
                cursor="hand2"
            ).pack(side="right", padx=(8, 0))

    def delete_favourite(item_id):
        confirm = messagebox.askyesno(
            "Delete Favourite",
            "Are you sure you want to remove this place?",
            parent=window
        )
        if confirm:
            database.delete_favourite(item_id)
            refresh_favourites()

    refresh_favourites()


# ================= SEARCH HISTORY =================

def show_history():
    window = tk.Toplevel(root)
    window.title("Search History")
    window.geometry("600x500")
    window.configure(bg=BG)

    tk.Label(
        window,
        text="◷  Recent Searches",
        font=("Segoe UI", 19, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(anchor="w", padx=25, pady=(20, 12))

    container = tk.Frame(window, bg=BG)
    container.pack(fill="both", expand=True, padx=15, pady=(0, 15))

    canvas = tk.Canvas(container, bg=BG, highlightthickness=0)
    scrollbar = ttk.Scrollbar(
        container,
        orient="vertical",
        command=canvas.yview,
        style="Wayfinder.Vertical.TScrollbar"
    )
    canvas.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    list_frame = tk.Frame(canvas, bg=BG)
    canvas_window = canvas.create_window(
        (0, 0),
        window=list_frame,
        anchor="nw"
    )

    def update_scroll_region(event=None):
        canvas.configure(scrollregion=canvas.bbox("all"))

    list_frame.bind("<Configure>", update_scroll_region)
    canvas.bind(
        "<Configure>",
        lambda event: canvas.itemconfig(canvas_window, width=event.width)
    )

    def on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind(
        "<Enter>",
        lambda event: canvas.bind_all("<MouseWheel>", on_mousewheel)
    )
    canvas.bind(
        "<Leave>",
        lambda event: canvas.unbind_all("<MouseWheel>")
    )

    def refresh_history():
        for widget in list_frame.winfo_children():
            widget.destroy()

        records = database.get_history()

        if not records:
            tk.Label(
                list_frame,
                text="No search history available.",
                font=("Segoe UI", 11),
                bg=BG,
                fg=GRAY
            ).pack(pady=30)
            canvas.configure(scrollregion=canvas.bbox("all"))
            return

        for record in records:
            card = tk.Frame(list_frame, bg=WHITE, padx=15, pady=10)
            card.pack(fill="x", padx=10, pady=5)

            top_row = tk.Frame(card, bg=WHITE)
            top_row.pack(fill="x")

            tk.Label(
                top_row,
                text="FROM",
                font=("Segoe UI", 8, "bold"),
                bg=WHITE,
                fg=GRAY
            ).pack(side="left")

            tk.Button(
                top_row,
                text="×",
                command=lambda item_id=record[0]: delete_history(item_id),
                font=("Segoe UI", 16, "bold"),
                bg=DELETE_BG,
                fg=RED,
                activebackground=RED,
                activeforeground=WHITE,
                relief="flat",
                bd=0,
                width=2,
                cursor="hand2"
            ).pack(side="right")

            tk.Label(
                card,
                text=record[1],
                font=("Segoe UI", 10),
                bg=WHITE,
                fg=TEXT,
                wraplength=450,
                justify="left"
            ).pack(anchor="w", pady=(2, 5))

            tk.Label(
                card,
                text="TO",
                font=("Segoe UI", 8, "bold"),
                bg=WHITE,
                fg=GRAY
            ).pack(anchor="w")

            tk.Label(
                card,
                text=record[2],
                font=("Segoe UI", 10),
                bg=WHITE,
                fg=TEXT,
                wraplength=450,
                justify="left"
            ).pack(anchor="w", pady=(2, 0))

        canvas.configure(scrollregion=canvas.bbox("all"))

    def delete_history(item_id):
        confirm = messagebox.askyesno(
            "Delete Search",
            "Are you sure you want to remove this search?",
            parent=window
        )
        if confirm:
            database.delete_history(item_id)
            refresh_history()

    def close_history():
        canvas.unbind_all("<MouseWheel>")
        window.destroy()

    refresh_history()
    window.protocol("WM_DELETE_WINDOW", close_history)


# ================= CLEAR FIELDS =================

def clear_fields():
    global current_route

    start_entry.delete(0, tk.END)
    destination_entry.delete(0, tk.END)

    distance_value.config(text="-- km")
    time_value.config(text="-- min")

    start_result.config(
        text="Your starting location will appear here."
    )
    destination_result.config(
        text="Your destination will appear here."
    )

    status_label.config(
        text="●  Ready to find your route",
        fg=GRAY
    )

    current_route = None

# ================= HOME & UNIVERSITY SHORTCUTS =================

HOME_FILE = "home_location.txt"

UNIVERSITY_ADDRESS = "KASBIT Gulshan Campus, Karachi, Pakistan"


def go_home():

    try:
        with open(HOME_FILE, "r") as file:
            home_address = file.read().strip()
    except FileNotFoundError:
        home_address = ""

    if not home_address:
        home_address = simpledialog.askstring(
            "Set Home Location",
            "Enter your home address:",
            parent=root
        )

        if not home_address:
            return

        with open(HOME_FILE, "w") as file:
            file.write(home_address)

    destination_entry.delete(0, tk.END)
    destination_entry.insert(0, home_address)

    status_label.config(
        text="✓ Home location selected!",
        fg=GREEN
    )


def set_home():

    home_address = simpledialog.askstring(
        "Update Home Location",
        "Enter your home address:",
        parent=root
    )

    if home_address and home_address.strip():

        with open(HOME_FILE, "w") as file:
            file.write(home_address.strip())

        messagebox.showinfo(
            "Success",
            "Home location saved successfully!"
        )


def go_university():

    destination_entry.delete(0, tk.END)
    destination_entry.insert(0, UNIVERSITY_ADDRESS)

    status_label.config(
        text="✓ University selected!",
        fg=GREEN
    )

# ================= SIDEBAR =================

sidebar = tk.Frame(root, bg=SIDEBAR, width=235)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

logo_frame = tk.Frame(sidebar, bg=SIDEBAR)
logo_frame.pack(fill="x", padx=22, pady=(28, 4))

tk.Label(
    logo_frame,
    text="✦ WAYFINDER",
    font=("Segoe UI", 20, "bold"),
    bg=SIDEBAR,
    fg=WHITE
).pack(anchor="w")

tk.Label(
    sidebar,
    text="SMART NAVIGATION",
    font=("Segoe UI", 9, "bold"),
    bg=SIDEBAR,
    fg="#B2E5DD"
).pack(anchor="w", padx=25, pady=(3, 35))

tk.Label(
    sidebar,
    text="MENU",
    font=("Segoe UI", 9, "bold"),
    bg=SIDEBAR,
    fg="#A1D5CC"
).pack(anchor="w", padx=25, pady=(0, 10))


def sidebar_button(text, command):
    button = tk.Button(
        sidebar,
        text=text,
        command=command,
        font=("Segoe UI", 10, "bold"),
        bg=SIDEBAR,
        fg="#E0F2EF",
        activebackground=SIDEBAR_HOVER,
        activeforeground=WHITE,
        relief="flat",
        bd=0,
        anchor="w",
        padx=22,
        pady=12,
        cursor="hand2"
    )
    button.pack(fill="x", padx=10, pady=3)
    button.bind(
        "<Enter>",
        lambda event: button.config(bg=SIDEBAR_HOVER)
    )
    button.bind(
        "<Leave>",
        lambda event: button.config(bg=SIDEBAR)
    )


sidebar_button("⌂    Dashboard", clear_fields)
sidebar_button("★    Favourite Places", show_favourites)
sidebar_button("◷    Search History", show_history)

bottom_frame = tk.Frame(sidebar, bg=SIDEBAR)
bottom_frame.pack(side="bottom", fill="x", padx=22, pady=22)

tk.Label(
    bottom_frame,
    text="Find your way.",
    font=("Segoe UI", 12, "bold"),
    bg=SIDEBAR,
    fg=WHITE
).pack(anchor="w")

tk.Label(
    bottom_frame,
    text="Discover your world.",
    font=("Segoe UI", 9),
    bg=SIDEBAR,
    fg="#C5E8E2"
).pack(anchor="w", pady=(3, 0))


# ================= SCROLLABLE MAIN CONTENT =================

main_container = tk.Frame(root, bg=BG)
main_container.pack(
    side="left",
    fill="both",
    expand=True,
    padx=25,
    pady=5
)

main_canvas = tk.Canvas(
    main_container,
    bg=BG,
    highlightthickness=0
)

# Modern teal scrollbar
main_scrollbar = ttk.Scrollbar(
    main_container,
    orient="vertical",
    command=main_canvas.yview,
    style="Wayfinder.Vertical.TScrollbar"
)

main_canvas.configure(
    yscrollcommand=main_scrollbar.set
)

main_scrollbar.pack(side="right", fill="y")
main_canvas.pack(side="left", fill="both", expand=True)

main = tk.Frame(main_canvas, bg=BG)

canvas_window = main_canvas.create_window(
    (0, 0),
    window=main,
    anchor="nw"
)


def update_scroll(event):
    main_canvas.configure(
        scrollregion=main_canvas.bbox("all")
    )


main.bind("<Configure>", update_scroll)

main_canvas.bind(
    "<Configure>",
    lambda event: main_canvas.itemconfig(
        canvas_window,
        width=event.width
    )
)


def dashboard_mousewheel(event):
    main_canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )


main_canvas.bind(
    "<Enter>",
    lambda event: main_canvas.bind_all(
        "<MouseWheel>", dashboard_mousewheel
    )
)

main_canvas.bind(
    "<Leave>",
    lambda event: main_canvas.unbind_all("<MouseWheel>")
)


# ================= HEADER =================

header = tk.Frame(main, bg=BG)
header.pack(fill="x")

tk.Label(
    header,
    text="Good day! 👋",
    font=("Segoe UI", 11),
    bg=BG,
    fg=GRAY
).pack(anchor="w")

tk.Label(
    header,
    text="Where would you like to go?",
    font=("Segoe UI", 23, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w", pady=(2, 2))

tk.Label(
    header,
    text="Plan your journey and explore new places with WAYFINDER.",
    font=("Segoe UI", 9),
    bg=BG,
    fg=GRAY
).pack(anchor="w")



# Navigation illustration on the right side of the dashboard header
header.configure(height=220)
header.pack_propagate(False)

header_illustration = draw_navigation_illustration(
    header, width=270, height=135, bg=BG
)
header_illustration.place(relx=1.0, rely=0.5, anchor='e')

# ================= QUICK LOCATION SHORTCUTS =================

shortcut_frame = tk.Frame(main, bg=BG)
shortcut_frame.pack(fill="x", pady=(12, 8))

tk.Label(
    shortcut_frame,
    text="Quick Destinations",
    font=("Segoe UI", 14, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w", pady=(0, 8))

shortcut_buttons = tk.Frame(shortcut_frame, bg=BG)
shortcut_buttons.pack(anchor="w")

create_button(
    shortcut_buttons,
    "🏠  Home",
    go_home,
    WHITE,
    TEXT,
    25,
    10
).pack(side="left", padx=(0, 10))

create_button(
    shortcut_buttons,
    "🎓  University",
    go_university,
    WHITE,
    TEXT,
    25,
    10
).pack(side="left", padx=(0, 10))

create_button(
    shortcut_buttons,
    "⚙  Set Home",
    set_home,
    LIGHT_BLUE,
    BLUE_DARK,
    20,
    10
).pack(side="left")

# ================= SEARCH CARD =================

search_card = tk.Frame(
    main,
    bg=WHITE,
    padx=22,
    pady=12,
    highlightbackground=BORDER,
    highlightthickness=1
)
search_card.pack(fill="x", pady=(7, 5))

tk.Label(
    search_card,
    text="⌕  PLAN YOUR JOURNEY",
    font=("Segoe UI", 13, "bold"),
    bg=WHITE,
    fg=TEXT
).pack(anchor="w", pady=(0, 9))

tk.Label(
    search_card,
    text="STARTING LOCATION",
    font=("Segoe UI", 9, "bold"),
    bg=WHITE,
    fg=GRAY
).pack(anchor="w")

start_entry = tk.Entry(
    search_card,
    font=("Segoe UI", 11),
    bg=INPUT_BG,
    fg=TEXT,
    relief="flat",
    highlightthickness=1,
    highlightbackground=BORDER,
    highlightcolor=BLUE
)
start_entry.pack(fill="x", ipady=7, pady=(4, 8))

tk.Label(
    search_card,
    text="DESTINATION",
    font=("Segoe UI", 9, "bold"),
    bg=WHITE,
    fg=GRAY
).pack(anchor="w")

destination_entry = tk.Entry(
    search_card,
    font=("Segoe UI", 11),
    bg=INPUT_BG,
    fg=TEXT,
    relief="flat",
    highlightthickness=1,
    highlightbackground=BORDER,
    highlightcolor=BLUE
)
destination_entry.pack(fill="x", ipady=7, pady=(4, 10))


# ================= SEARCH BUTTONS =================

button_frame = tk.Frame(search_card, bg=WHITE)
button_frame.pack(anchor="w")

nearby_category = tk.StringVar(value="Hospitals")

style = ttk.Style()
style.theme_use("clam")

# WAYFINDER scrollbar styling
style.configure(
    "Wayfinder.Vertical.TScrollbar",
    background="#0F766E",
    troughcolor="#D5EAE5",
    bordercolor=BG,
    arrowcolor="#0F766E",
    lightcolor="#0F766E",
    darkcolor="#0F766E",
    width=9
)

style.map(
    "Wayfinder.Vertical.TScrollbar",
    background=[
        ("active", "#115E59"),
        ("!active", "#0F766E")
    ]
)
style.configure(
    "TCombobox",
    fieldbackground=WHITE,
    background=WHITE,
    foreground=TEXT,
    arrowcolor=SIDEBAR,
    bordercolor=BORDER,
    lightcolor=BORDER,
    darkcolor=BORDER
)
style.map(
    "TCombobox",
    fieldbackground=[("readonly", WHITE)],
    foreground=[("readonly", TEXT)],
    selectbackground=[("readonly", WHITE)],
    selectforeground=[("readonly", TEXT)]
)

nearby_dropdown = ttk.Combobox(
    button_frame,
    textvariable=nearby_category,
    values=[
        "Hospitals",
        "Restaurants",
        "Petrol Pumps",
        "ATMs",
        "Pharmacies"
    ],
    state="readonly",
    width=14,
    font=("Segoe UI", 10)
)
nearby_dropdown.pack(side="left", padx=(0, 8), ipady=5)

create_button(
    button_frame, "Find Route  →", find_route,
    BLUE, WHITE, 22, 7
).pack(side="left", padx=(0, 9))

create_button(
    button_frame, "★  Save Favourite", save_favourite,
    LIGHT_BLUE, BLUE_DARK, 16, 7
).pack(side="left", padx=(0, 9))

create_button(
    button_frame, "Clear", clear_fields,
    "#E6F2EF", TEXT, 16, 7
).pack(side="left", padx=(0, 9))

create_button(
    button_frame, "🌍 View Map", view_map,
    GREEN, WHITE, 18, 7
).pack(side="left")

create_button(
    button_frame, "📍 Find Nearby", find_nearby,
    LIGHT_GREEN, GREEN, 16, 7
).pack(side="left", padx=(8, 0))


# ================= STATUS =================

status_label = tk.Label(
    main,
    text="●  Ready to find your route",
    font=("Segoe UI", 9, "bold"),
    bg=BG,
    fg=GRAY
)
status_label.pack(anchor="w", pady=(0, 9))


# ================= JOURNEY OVERVIEW =================

tk.Label(
    main,
    text="Journey Overview",
    font=("Segoe UI", 16, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w", pady=(2, 9))

info_frame = tk.Frame(main, bg=BG)
info_frame.pack(fill="x")

distance_card = tk.Frame(
    info_frame,
    bg=WHITE,
    padx=20,
    pady=9,
    height=100,
    highlightbackground=BORDER,
    highlightthickness=1
)
distance_card.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 8)
)
distance_card.pack_propagate(False)

tk.Label(
    distance_card,
    text="↗  TOTAL DISTANCE",
    font=("Segoe UI", 9, "bold"),
    bg=WHITE,
    fg=GRAY
).pack(anchor="w")

distance_value = tk.Label(
    distance_card,
    text="-- km",
    font=("Segoe UI", 23, "bold"),
    bg=WHITE,
    fg=BLUE
)
distance_value.pack(anchor="w", pady=(6, 0))

time_card = tk.Frame(
    info_frame,
    bg=WHITE,
    padx=20,
    pady=9,
    height=100,
    highlightbackground=BORDER,
    highlightthickness=1
)
time_card.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(8, 0)
)
time_card.pack_propagate(False)

tk.Label(
    time_card,
    text="◷  ESTIMATED TIME",
    font=("Segoe UI", 9, "bold"),
    bg=WHITE,
    fg=GRAY
).pack(anchor="w")

time_value = tk.Label(
    time_card,
    text="-- min",
    font=("Segoe UI", 23, "bold"),
    bg=WHITE,
    fg=GREEN
)
time_value.pack(anchor="w", pady=(6, 0))


# ================= JOURNEY DETAILS =================

details_card = tk.Frame(
    main,
    bg=WHITE,
    padx=20,
    pady=10,
    highlightbackground=BORDER,
    highlightthickness=1
)
details_card.pack(fill="x", pady=(5, 0))

tk.Label(
    details_card,
    text="Journey Details",
    font=("Segoe UI", 14, "bold"),
    bg=WHITE,
    fg=TEXT
).pack(anchor="w", pady=(0, 7))

tk.Label(
    details_card,
    text="●  STARTING POINT",
    font=("Segoe UI", 9, "bold"),
    bg=WHITE,
    fg=BLUE
).pack(anchor="w")

start_result = tk.Label(
    details_card,
    text="Your starting location will appear here.",
    font=("Segoe UI", 9),
    bg=WHITE,
    fg=GRAY,
    wraplength=850,
    justify="left"
)
start_result.pack(anchor="w", pady=(3, 8))

tk.Label(
    details_card,
    text="●  DESTINATION",
    font=("Segoe UI", 9, "bold"),
    bg=WHITE,
    fg=GREEN
).pack(anchor="w")

destination_result = tk.Label(
    details_card,
    text="Your destination will appear here.",
    font=("Segoe UI", 9),
    bg=WHITE,
    fg=GRAY,
    wraplength=850,
    justify="left"
)
destination_result.pack(anchor="w", pady=(3, 0))


# ================= FOOTER =================

tk.Label(
    main,
    text="WAYFINDER  •  Smart Navigation System",
    font=("Segoe UI", 8),
    bg=BG,
    fg="#91AAA5"
).pack(anchor="center", pady=(8, 0))


# ================= WELCOME SCREEN =================

def open_dashboard():
    welcome_screen.destroy()
    root.title("WAYFINDER | Smart Navigation")


welcome_screen = tk.Frame(root, bg=SIDEBAR)
welcome_screen.place(x=0, y=0, relwidth=1, relheight=1)

welcome_content = tk.Frame(welcome_screen, bg=SIDEBAR)
welcome_content.place(relx=0.5, rely=0.5, anchor="center")

welcome_illustration = draw_navigation_illustration(
    welcome_content, width=220, height=125, bg=SIDEBAR
)
welcome_illustration.configure(bg=SIDEBAR)
welcome_illustration.pack(pady=(0, 8))

tk.Label(
    welcome_content,
    text="✦ WAYFINDER",
    font=("Segoe UI", 36, "bold"),
    bg=SIDEBAR,
    fg=WHITE
).pack()

tk.Label(
    welcome_content,
    text="SMART NAVIGATION & ROUTE FINDER",
    font=("Segoe UI", 11, "bold"),
    bg=SIDEBAR,
    fg="#B2E5DD"
).pack(pady=(8, 18))

tk.Label(
    welcome_content,
    text="Find Your Way, Discover Your World.",
    font=("Segoe UI", 17),
    bg=SIDEBAR,
    fg=WHITE
).pack(pady=(0, 10))

tk.Label(
    welcome_content,
    text="Plan your journey, explore nearby places, and\nreach your destination with ease.",
    font=("Segoe UI", 11),
    bg=SIDEBAR,
    fg="#D0EAE5",
    justify="center"
).pack(pady=(0, 30))

get_started_button = tk.Button(
    welcome_content,
    text="GET STARTED   →",
    command=open_dashboard,
    font=("Segoe UI", 12, "bold"),
    bg=WHITE,
    fg=SIDEBAR,
    activebackground="#D1FAE5",
    activeforeground=SIDEBAR_HOVER,
    relief="flat",
    bd=0,
    padx=38,
    pady=15,
    cursor="hand2"
)
get_started_button.pack()
get_started_button.bind(
    "<Enter>",
    lambda event: get_started_button.config(bg="#D1FAE5")
)
get_started_button.bind(
    "<Leave>",
    lambda event: get_started_button.config(bg=WHITE)
)

tk.Label(
    welcome_screen,
    text="WAYFINDER  •  Your journey starts here",
    font=("Segoe UI", 9),
    bg=SIDEBAR,
    fg="#B2DAD3"
).place(relx=0.5, rely=0.96, anchor="center")


# ================= START APPLICATION =================

root.mainloop()
