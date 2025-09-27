ttk::style theme create azure-dark -parent clam -settings {
    ttk::style configure . -background #1e1e1e -foreground #dcdcdc -font "Segoe UI 10"

    ttk::style configure TFrame -background #1e1e1e
    ttk::style configure TLabel -background #1e1e1e -foreground #dcdcdc
    ttk::style configure TButton -background #2d2d2d -foreground #ffffff -padding 6
    ttk::style map TButton -background [list active #3c3c3c]

    ttk::style configure TEntry -fieldbackground #2d2d2d -foreground #ffffff
    ttk::style configure TCombobox -fieldbackground #2d2d2d -foreground #ffffff
    ttk::style configure Treeview -background #2d2d2d -fieldbackground #2d2d2d -foreground #ffffff
    ttk::style map Treeview -background [list selected #444444] -foreground [list selected #ffffff]

    ttk::style configure TNotebook -background #1e1e1e
    ttk::style configure TNotebook.Tab -background #2d2d2d -foreground #dcdcdc
    ttk::style map TNotebook.Tab -background [list selected #3c3c3c] -foreground [list selected #ffffff]

    ttk::style configure TScrollbar -background #2d2d2d
    ttk::style map TScrollbar -background [list active #3c3c3c]
}

