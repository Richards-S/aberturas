def aplicar_colores_por_estado(treeview):
    # Configurar estilos por estado
    treeview.tag_configure("pendiente", background="#FFF3CD")     # amarillo claro
    treeview.tag_configure("pagado", background="#D4EDDA")         # verde claro
    treeview.tag_configure("vendido", background="#CCE5FF")        # azul claro
    treeview.tag_configure("encurso", background="#E2E3E5")        # gris claro
    treeview.tag_configure("cancelado", background="#F8D7DA")      # rojo claro

    # Aplicar tags por fila
    for item in treeview.get_children():
        valores = treeview.item(item, "values")
        estado = valores[-1].strip().lower()  # asumimos que el estado está en la última columna
        if estado in ["pendiente", "pagado", "vendido", "encurso", "cancelado"]:
            treeview.item(item, tags=(estado,))
        else:
            treeview.item(item, tags=())  # Sin tag si el estado no coincide        