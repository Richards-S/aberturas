# 📦 Proyecto Aberturas — Documentación Técnica

Generado automáticamente el 2025-09-24 02:38:54
Este documento proporciona una visión general de la estructura del proyecto, incluyendo las principales carpetas y archivos, así como su propósito.

## 🗂️ Estructura de carpetas

### 📁 Dao
```
📂 dao
│   └── auditoria_dao.py  (45 líneas)
│   └── base_dao.py  (35 líneas)
│   └── cliente_dao.py  (62 líneas)
│   └── configuracionSistema_dao.py  (14 líneas)
│   └── dao_map.py  (27 líneas)
│   └── detalle_presupuesto_dao.py  (74 líneas)
│   └── facturas_dao.py  (56 líneas)
│   └── factura_dao.py  (46 líneas)
│   └── material_dao.py  (47 líneas)
│   └── presupuesto_dao.py  (46 líneas)
│   └── producto_dao.py  (48 líneas)
│   └── proveedor_dao.py  (41 líneas)
│   └── usuario_dao.py  (64 líneas)
│   └── venta_dao.py  (67 líneas)
│   └── __initt__.py  (0 líneas)
```

### 📁 Scripts
```
📂 scripts
│   └── analizar_iu.py  (32 líneas)
│   └── backup_db.py  (19 líneas)
│   └── cargar_tareas_sistema.py  (31 líneas)
│   └── crear_admin.py  (43 líneas)
│   └── detectar_import_view.py  (16 líneas)
│   └── generar_README.py  (96 líneas)
│   └── seed_data.py  (30 líneas)
│   └── update_prices.py  (24 líneas)
│   📂 __pycache__
```

### 📁 Database
```
📂 database
│   └── db_connection.py  (7 líneas)
│   └── db_init.py  (189 líneas)
│   └── db_utils.py  (83 líneas)
│   📂 __pycache__
```

### 📁 Utils
```
📂 utils
│   └── auditoria.py  (27 líneas)
│   └── excel_generator.py  (0 líneas)
│   └── export_facturas.py  (81 líneas)
│   └── export_utils.py  (58 líneas)
│   └── hash_utils.py  (0 líneas)
│   └── helpers.py  (0 líneas)
│   └── layout_manager.py  (17 líneas)
│   └── pdf_generator.py  (0 líneas)
│   └── styles.py  (0 líneas)
│   └── updater.py  (0 líneas)
│   └── validation.py  (0 líneas)
│   📂 __pycache__
```

### 📁 Iu
```
📂 IU
│   📂 configuraciones
│   │   └── configuracio_sistema.py  (30 líneas)
│   📂 formularios
│   │   └── clientes_view.py  (79 líneas)
│   │   └── cortes_view.py  (0 líneas)
│   │   └── dashboard_view.py  (156 líneas)
│   │   └── facturas_view.py  (46 líneas)
│   │   └── login_view.py  (250 líneas)
│   │   └── materiales_view.py  (106 líneas)
│   │   └── presupuestos_view.py  (132 líneas)
│   │   └── productos_view.py  (106 líneas)
│   │   └── proveedores_view.py  (77 líneas)
│   │   └── reportes_view.py  (68 líneas)
│   │   └── usuarios_view.py  (171 líneas)
│   │   └── ventas_view.py  (38 líneas)
│   │   📂 __pycache__
│   📂 Paneles
│   │   └── botones.py  (100 líneas)
│   │   └── panel_progreso.py  (106 líneas)
│   │   └── progreso_tareas.py  (109 líneas)
│   │   └── table_scroll.py  (43 líneas)
│   📂 __pycache__
```

### 📁 Controllers
```
📂 controllers
│   └── clientes_controller.py  (85 líneas)
│   └── cortes_controller.py  (0 líneas)
│   └── detalle_presupuesto_controller.py  (59 líneas)
│   └── facturas_controller.py  (86 líneas)
│   └── materiales_controller.py  (92 líneas)
│   └── presupuestos_controller.py  (97 líneas)
│   └── productos_controller.py  (94 líneas)
│   └── proveedores_controller.py  (90 líneas)
│   └── usuarios_controller.py  (102 líneas)
│   └── ventas_controller.py  (118 líneas)
│   📂 __pycache__
```

### 📁 Docs
```
📂 docs
```

### 📁 Raíz del proyecto
```
📂 .
│   └── main.py  (50 líneas)
│   📂 .git
│   │   📂 hooks
│   │   📂 info
│   │   📂 logs
│   │   │   📂 refs
│   │   │   │   📂 heads
│   │   │   │   📂 remotes
│   │   │   │   │   📂 origin
│   │   📂 objects
│   │   │   📂 01
│   │   │   📂 02
│   │   │   📂 03
│   │   │   📂 06
│   │   │   📂 08
│   │   │   📂 0a
│   │   │   📂 0b
│   │   │   📂 0e
│   │   │   📂 0f
│   │   │   📂 10
│   │   │   📂 13
│   │   │   📂 15
│   │   │   📂 16
│   │   │   📂 17
│   │   │   📂 19
│   │   │   📂 1a
│   │   │   📂 1c
│   │   │   📂 1d
│   │   │   📂 1e
│   │   │   📂 20
│   │   │   📂 22
│   │   │   📂 23
│   │   │   📂 24
│   │   │   📂 25
│   │   │   📂 28
│   │   │   📂 2b
│   │   │   📂 2c
│   │   │   📂 2d
│   │   │   📂 30
│   │   │   📂 31
│   │   │   📂 32
│   │   │   📂 34
│   │   │   📂 35
│   │   │   📂 37
│   │   │   📂 39
│   │   │   📂 3b
│   │   │   📂 3c
│   │   │   📂 3d
│   │   │   📂 40
│   │   │   📂 43
│   │   │   📂 47
│   │   │   📂 48
│   │   │   📂 4b
│   │   │   📂 4c
│   │   │   📂 4d
│   │   │   📂 4e
│   │   │   📂 4f
│   │   │   📂 50
│   │   │   📂 52
│   │   │   📂 53
│   │   │   📂 54
│   │   │   📂 55
│   │   │   📂 56
│   │   │   📂 57
│   │   │   📂 58
│   │   │   📂 59
│   │   │   📂 5d
│   │   │   📂 5e
│   │   │   📂 60
│   │   │   📂 61
│   │   │   📂 64
│   │   │   📂 65
│   │   │   📂 66
│   │   │   📂 6a
│   │   │   📂 6d
│   │   │   📂 6e
│   │   │   📂 6f
│   │   │   📂 70
│   │   │   📂 71
│   │   │   📂 72
│   │   │   📂 74
│   │   │   📂 76
│   │   │   📂 77
│   │   │   📂 78
│   │   │   📂 79
│   │   │   📂 7a
│   │   │   📂 7c
│   │   │   📂 7e
│   │   │   📂 7f
│   │   │   📂 82
│   │   │   📂 83
│   │   │   📂 85
│   │   │   📂 87
│   │   │   📂 88
│   │   │   📂 89
│   │   │   📂 8b
│   │   │   📂 8c
│   │   │   📂 8d
│   │   │   📂 8e
│   │   │   📂 8f
│   │   │   📂 91
│   │   │   📂 93
│   │   │   📂 94
│   │   │   📂 98
│   │   │   📂 99
│   │   │   📂 9a
│   │   │   📂 9d
│   │   │   📂 9f
│   │   │   📂 a1
│   │   │   📂 a3
│   │   │   📂 a4
│   │   │   📂 a5
│   │   │   📂 a6
│   │   │   📂 a8
│   │   │   📂 ab
│   │   │   📂 ac
│   │   │   📂 ae
│   │   │   📂 b0
│   │   │   📂 b1
│   │   │   📂 b4
│   │   │   📂 b5
│   │   │   📂 b7
│   │   │   📂 b8
│   │   │   📂 ba
│   │   │   📂 bc
│   │   │   📂 bd
│   │   │   📂 c0
│   │   │   📂 c2
│   │   │   📂 c3
│   │   │   📂 c7
│   │   │   📂 c8
│   │   │   📂 c9
│   │   │   📂 ca
│   │   │   📂 cb
│   │   │   📂 cc
│   │   │   📂 cd
│   │   │   📂 d0
│   │   │   📂 d1
│   │   │   📂 d2
│   │   │   📂 d4
│   │   │   📂 d6
│   │   │   📂 d8
│   │   │   📂 da
│   │   │   📂 dc
│   │   │   📂 de
│   │   │   📂 df
│   │   │   📂 e0
│   │   │   📂 e2
│   │   │   📂 e4
│   │   │   📂 e5
│   │   │   📂 e6
│   │   │   📂 e7
│   │   │   📂 e8
│   │   │   📂 e9
│   │   │   📂 ea
│   │   │   📂 ee
│   │   │   📂 f1
│   │   │   📂 f2
│   │   │   📂 f5
│   │   │   📂 f6
│   │   │   📂 f7
│   │   │   📂 fa
│   │   │   📂 fb
│   │   │   📂 fd
│   │   │   📂 info
│   │   │   📂 pack
│   │   📂 refs
│   │   │   📂 heads
│   │   │   📂 remotes
│   │   │   │   📂 origin
│   │   │   📂 tags
│   📂 activate
│   │   📂 Include
│   │   📂 Lib
│   │   │   📂 site-packages
│   │   │   │   📂 pip
│   │   │   │   │   └── __main__.py  (24 líneas)
│   │   │   │   │   └── __pip-runner__.py  (50 líneas)
│   │   │   │   │   📂 _internal
│   │   │   │   │   │   └── build_env.py  (349 líneas)
│   │   │   │   │   │   └── cache.py  (291 líneas)
│   │   │   │   │   │   └── configuration.py  (397 líneas)
│   │   │   │   │   │   └── exceptions.py  (881 líneas)
│   │   │   │   │   │   └── main.py  (12 líneas)
│   │   │   │   │   │   └── pyproject.py  (182 líneas)
│   │   │   │   │   │   └── self_outdated_check.py  (254 líneas)
│   │   │   │   │   │   └── wheel_builder.py  (334 líneas)
│   │   │   │   │   │   📂 cli
│   │   │   │   │   │   │   └── autocompletion.py  (184 líneas)
│   │   │   │   │   │   │   └── base_command.py  (244 líneas)
│   │   │   │   │   │   │   └── cmdoptions.py  (1138 líneas)
│   │   │   │   │   │   │   └── command_context.py  (28 líneas)
│   │   │   │   │   │   │   └── index_command.py  (175 líneas)
│   │   │   │   │   │   │   └── main.py  (80 líneas)
│   │   │   │   │   │   │   └── main_parser.py  (134 líneas)
│   │   │   │   │   │   │   └── parser.py  (298 líneas)
│   │   │   │   │   │   │   └── progress_bars.py  (151 líneas)
│   │   │   │   │   │   │   └── req_command.py  (351 líneas)
│   │   │   │   │   │   │   └── spinners.py  (235 líneas)
│   │   │   │   │   │   │   └── status_codes.py  (6 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 commands
│   │   │   │   │   │   │   └── cache.py  (231 líneas)
│   │   │   │   │   │   │   └── check.py  (66 líneas)
│   │   │   │   │   │   │   └── completion.py  (135 líneas)
│   │   │   │   │   │   │   └── configuration.py  (288 líneas)
│   │   │   │   │   │   │   └── debug.py  (203 líneas)
│   │   │   │   │   │   │   └── download.py  (145 líneas)
│   │   │   │   │   │   │   └── freeze.py  (107 líneas)
│   │   │   │   │   │   │   └── hash.py  (58 líneas)
│   │   │   │   │   │   │   └── help.py  (40 líneas)
│   │   │   │   │   │   │   └── index.py  (159 líneas)
│   │   │   │   │   │   │   └── inspect.py  (92 líneas)
│   │   │   │   │   │   │   └── install.py  (798 líneas)
│   │   │   │   │   │   │   └── list.py  (400 líneas)
│   │   │   │   │   │   │   └── lock.py  (170 líneas)
│   │   │   │   │   │   │   └── search.py  (178 líneas)
│   │   │   │   │   │   │   └── show.py  (231 líneas)
│   │   │   │   │   │   │   └── uninstall.py  (113 líneas)
│   │   │   │   │   │   │   └── wheel.py  (181 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 distributions
│   │   │   │   │   │   │   └── base.py  (55 líneas)
│   │   │   │   │   │   │   └── installed.py  (33 líneas)
│   │   │   │   │   │   │   └── sdist.py  (165 líneas)
│   │   │   │   │   │   │   └── wheel.py  (44 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 index
│   │   │   │   │   │   │   └── collector.py  (489 líneas)
│   │   │   │   │   │   │   └── package_finder.py  (1059 líneas)
│   │   │   │   │   │   │   └── sources.py  (287 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 locations
│   │   │   │   │   │   │   └── base.py  (82 líneas)
│   │   │   │   │   │   │   └── _distutils.py  (173 líneas)
│   │   │   │   │   │   │   └── _sysconfig.py  (215 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 metadata
│   │   │   │   │   │   │   └── base.py  (685 líneas)
│   │   │   │   │   │   │   └── pkg_resources.py  (298 líneas)
│   │   │   │   │   │   │   └── _json.py  (87 líneas)
│   │   │   │   │   │   │   📂 importlib
│   │   │   │   │   │   │   │   └── _compat.py  (87 líneas)
│   │   │   │   │   │   │   │   └── _dists.py  (223 líneas)
│   │   │   │   │   │   │   │   └── _envs.py  (143 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 models
│   │   │   │   │   │   │   └── candidate.py  (25 líneas)
│   │   │   │   │   │   │   └── direct_url.py  (227 líneas)
│   │   │   │   │   │   │   └── format_control.py  (78 líneas)
│   │   │   │   │   │   │   └── index.py  (28 líneas)
│   │   │   │   │   │   │   └── installation_report.py  (57 líneas)
│   │   │   │   │   │   │   └── link.py  (613 líneas)
│   │   │   │   │   │   │   └── pylock.py  (188 líneas)
│   │   │   │   │   │   │   └── scheme.py  (25 líneas)
│   │   │   │   │   │   │   └── search_scope.py  (126 líneas)
│   │   │   │   │   │   │   └── selection_prefs.py  (53 líneas)
│   │   │   │   │   │   │   └── target_python.py  (122 líneas)
│   │   │   │   │   │   │   └── wheel.py  (141 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 network
│   │   │   │   │   │   │   └── auth.py  (564 líneas)
│   │   │   │   │   │   │   └── cache.py  (133 líneas)
│   │   │   │   │   │   │   └── download.py  (342 líneas)
│   │   │   │   │   │   │   └── lazy_wheel.py  (213 líneas)
│   │   │   │   │   │   │   └── session.py  (528 líneas)
│   │   │   │   │   │   │   └── utils.py  (98 líneas)
│   │   │   │   │   │   │   └── xmlrpc.py  (61 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 operations
│   │   │   │   │   │   │   └── check.py  (175 líneas)
│   │   │   │   │   │   │   └── freeze.py  (259 líneas)
│   │   │   │   │   │   │   └── prepare.py  (742 líneas)
│   │   │   │   │   │   │   📂 build
│   │   │   │   │   │   │   │   └── build_tracker.py  (140 líneas)
│   │   │   │   │   │   │   │   └── metadata.py  (38 líneas)
│   │   │   │   │   │   │   │   └── metadata_editable.py  (41 líneas)
│   │   │   │   │   │   │   │   └── metadata_legacy.py  (73 líneas)
│   │   │   │   │   │   │   │   └── wheel.py  (38 líneas)
│   │   │   │   │   │   │   │   └── wheel_editable.py  (47 líneas)
│   │   │   │   │   │   │   │   └── wheel_legacy.py  (119 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 install
│   │   │   │   │   │   │   │   └── editable_legacy.py  (48 líneas)
│   │   │   │   │   │   │   │   └── wheel.py  (746 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 req
│   │   │   │   │   │   │   └── constructors.py  (562 líneas)
│   │   │   │   │   │   │   └── req_dependency_group.py  (75 líneas)
│   │   │   │   │   │   │   └── req_file.py  (620 líneas)
│   │   │   │   │   │   │   └── req_install.py  (937 líneas)
│   │   │   │   │   │   │   └── req_set.py  (81 líneas)
│   │   │   │   │   │   │   └── req_uninstall.py  (639 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 resolution
│   │   │   │   │   │   │   └── base.py  (20 líneas)
│   │   │   │   │   │   │   📂 legacy
│   │   │   │   │   │   │   │   └── resolver.py  (598 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 resolvelib
│   │   │   │   │   │   │   │   └── base.py  (142 líneas)
│   │   │   │   │   │   │   │   └── candidates.py  (582 líneas)
│   │   │   │   │   │   │   │   └── factory.py  (814 líneas)
│   │   │   │   │   │   │   │   └── found_candidates.py  (166 líneas)
│   │   │   │   │   │   │   │   └── provider.py  (276 líneas)
│   │   │   │   │   │   │   │   └── reporter.py  (85 líneas)
│   │   │   │   │   │   │   │   └── requirements.py  (247 líneas)
│   │   │   │   │   │   │   │   └── resolver.py  (336 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 utils
│   │   │   │   │   │   │   └── appdirs.py  (52 líneas)
│   │   │   │   │   │   │   └── compat.py  (85 líneas)
│   │   │   │   │   │   │   └── compatibility_tags.py  (201 líneas)
│   │   │   │   │   │   │   └── datetime.py  (10 líneas)
│   │   │   │   │   │   │   └── deprecation.py  (126 líneas)
│   │   │   │   │   │   │   └── direct_url_helpers.py  (87 líneas)
│   │   │   │   │   │   │   └── egg_link.py  (81 líneas)
│   │   │   │   │   │   │   └── entrypoints.py  (88 líneas)
│   │   │   │   │   │   │   └── filesystem.py  (152 líneas)
│   │   │   │   │   │   │   └── filetypes.py  (24 líneas)
│   │   │   │   │   │   │   └── glibc.py  (102 líneas)
│   │   │   │   │   │   │   └── hashes.py  (150 líneas)
│   │   │   │   │   │   │   └── logging.py  (364 líneas)
│   │   │   │   │   │   │   └── misc.py  (765 líneas)
│   │   │   │   │   │   │   └── packaging.py  (44 líneas)
│   │   │   │   │   │   │   └── retry.py  (45 líneas)
│   │   │   │   │   │   │   └── setuptools_build.py  (149 líneas)
│   │   │   │   │   │   │   └── subprocess.py  (248 líneas)
│   │   │   │   │   │   │   └── temp_dir.py  (294 líneas)
│   │   │   │   │   │   │   └── unpacking.py  (337 líneas)
│   │   │   │   │   │   │   └── urls.py  (55 líneas)
│   │   │   │   │   │   │   └── virtualenv.py  (105 líneas)
│   │   │   │   │   │   │   └── wheel.py  (132 líneas)
│   │   │   │   │   │   │   └── _jaraco_text.py  (109 líneas)
│   │   │   │   │   │   │   └── _log.py  (38 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 vcs
│   │   │   │   │   │   │   └── bazaar.py  (130 líneas)
│   │   │   │   │   │   │   └── git.py  (571 líneas)
│   │   │   │   │   │   │   └── mercurial.py  (186 líneas)
│   │   │   │   │   │   │   └── subversion.py  (335 líneas)
│   │   │   │   │   │   │   └── versioncontrol.py  (693 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   📂 _vendor
│   │   │   │   │   │   📂 cachecontrol
│   │   │   │   │   │   │   └── adapter.py  (168 líneas)
│   │   │   │   │   │   │   └── cache.py  (75 líneas)
│   │   │   │   │   │   │   └── controller.py  (511 líneas)
│   │   │   │   │   │   │   └── filewrapper.py  (119 líneas)
│   │   │   │   │   │   │   └── heuristics.py  (157 líneas)
│   │   │   │   │   │   │   └── serialize.py  (146 líneas)
│   │   │   │   │   │   │   └── wrapper.py  (43 líneas)
│   │   │   │   │   │   │   └── _cmd.py  (70 líneas)
│   │   │   │   │   │   │   📂 caches
│   │   │   │   │   │   │   │   └── file_cache.py  (145 líneas)
│   │   │   │   │   │   │   │   └── redis_cache.py  (48 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 certifi
│   │   │   │   │   │   │   └── core.py  (83 líneas)
│   │   │   │   │   │   │   └── __main__.py  (12 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 dependency_groups
│   │   │   │   │   │   │   └── _implementation.py  (209 líneas)
│   │   │   │   │   │   │   └── _lint_dependency_groups.py  (59 líneas)
│   │   │   │   │   │   │   └── _pip_wrapper.py  (62 líneas)
│   │   │   │   │   │   │   └── _toml_compat.py  (9 líneas)
│   │   │   │   │   │   │   └── __main__.py  (65 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 distlib
│   │   │   │   │   │   │   └── compat.py  (1137 líneas)
│   │   │   │   │   │   │   └── resources.py  (358 líneas)
│   │   │   │   │   │   │   └── scripts.py  (447 líneas)
│   │   │   │   │   │   │   └── util.py  (1984 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 distro
│   │   │   │   │   │   │   └── distro.py  (1403 líneas)
│   │   │   │   │   │   │   └── __main__.py  (4 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 idna
│   │   │   │   │   │   │   └── codec.py  (122 líneas)
│   │   │   │   │   │   │   └── compat.py  (15 líneas)
│   │   │   │   │   │   │   └── core.py  (437 líneas)
│   │   │   │   │   │   │   └── idnadata.py  (4243 líneas)
│   │   │   │   │   │   │   └── intranges.py  (57 líneas)
│   │   │   │   │   │   │   └── package_data.py  (1 líneas)
│   │   │   │   │   │   │   └── uts46data.py  (8681 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 msgpack
│   │   │   │   │   │   │   └── exceptions.py  (48 líneas)
│   │   │   │   │   │   │   └── ext.py  (170 líneas)
│   │   │   │   │   │   │   └── fallback.py  (929 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 packaging
│   │   │   │   │   │   │   └── markers.py  (362 líneas)
│   │   │   │   │   │   │   └── metadata.py  (862 líneas)
│   │   │   │   │   │   │   └── requirements.py  (91 líneas)
│   │   │   │   │   │   │   └── specifiers.py  (1019 líneas)
│   │   │   │   │   │   │   └── tags.py  (656 líneas)
│   │   │   │   │   │   │   └── utils.py  (163 líneas)
│   │   │   │   │   │   │   └── version.py  (582 líneas)
│   │   │   │   │   │   │   └── _elffile.py  (109 líneas)
│   │   │   │   │   │   │   └── _manylinux.py  (262 líneas)
│   │   │   │   │   │   │   └── _musllinux.py  (85 líneas)
│   │   │   │   │   │   │   └── _parser.py  (353 líneas)
│   │   │   │   │   │   │   └── _structures.py  (61 líneas)
│   │   │   │   │   │   │   └── _tokenizer.py  (195 líneas)
│   │   │   │   │   │   │   📂 licenses
│   │   │   │   │   │   │   │   └── _spdx.py  (759 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 pkg_resources
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 platformdirs
│   │   │   │   │   │   │   └── android.py  (249 líneas)
│   │   │   │   │   │   │   └── api.py  (299 líneas)
│   │   │   │   │   │   │   └── macos.py  (144 líneas)
│   │   │   │   │   │   │   └── unix.py  (272 líneas)
│   │   │   │   │   │   │   └── version.py  (21 líneas)
│   │   │   │   │   │   │   └── windows.py  (272 líneas)
│   │   │   │   │   │   │   └── __main__.py  (55 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 pygments
│   │   │   │   │   │   │   └── console.py  (70 líneas)
│   │   │   │   │   │   │   └── filter.py  (70 líneas)
│   │   │   │   │   │   │   └── formatter.py  (129 líneas)
│   │   │   │   │   │   │   └── lexer.py  (963 líneas)
│   │   │   │   │   │   │   └── modeline.py  (43 líneas)
│   │   │   │   │   │   │   └── plugin.py  (72 líneas)
│   │   │   │   │   │   │   └── regexopt.py  (91 líneas)
│   │   │   │   │   │   │   └── scanner.py  (104 líneas)
│   │   │   │   │   │   │   └── sphinxext.py  (247 líneas)
│   │   │   │   │   │   │   └── style.py  (203 líneas)
│   │   │   │   │   │   │   └── token.py  (214 líneas)
│   │   │   │   │   │   │   └── unistring.py  (153 líneas)
│   │   │   │   │   │   │   └── util.py  (324 líneas)
│   │   │   │   │   │   │   └── __main__.py  (17 líneas)
│   │   │   │   │   │   │   📂 filters
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 formatters
│   │   │   │   │   │   │   │   └── _mapping.py  (23 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 lexers
│   │   │   │   │   │   │   │   └── python.py  (1201 líneas)
│   │   │   │   │   │   │   │   └── _mapping.py  (602 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 styles
│   │   │   │   │   │   │   │   └── _mapping.py  (54 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 pyproject_hooks
│   │   │   │   │   │   │   └── _impl.py  (410 líneas)
│   │   │   │   │   │   │   📂 _in_process
│   │   │   │   │   │   │   │   └── _in_process.py  (389 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 requests
│   │   │   │   │   │   │   └── adapters.py  (719 líneas)
│   │   │   │   │   │   │   └── api.py  (157 líneas)
│   │   │   │   │   │   │   └── auth.py  (314 líneas)
│   │   │   │   │   │   │   └── certs.py  (17 líneas)
│   │   │   │   │   │   │   └── compat.py  (90 líneas)
│   │   │   │   │   │   │   └── cookies.py  (561 líneas)
│   │   │   │   │   │   │   └── exceptions.py  (151 líneas)
│   │   │   │   │   │   │   └── help.py  (127 líneas)
│   │   │   │   │   │   │   └── hooks.py  (33 líneas)
│   │   │   │   │   │   │   └── models.py  (1039 líneas)
│   │   │   │   │   │   │   └── packages.py  (25 líneas)
│   │   │   │   │   │   │   └── sessions.py  (831 líneas)
│   │   │   │   │   │   │   └── status_codes.py  (128 líneas)
│   │   │   │   │   │   │   └── structures.py  (99 líneas)
│   │   │   │   │   │   │   └── utils.py  (1086 líneas)
│   │   │   │   │   │   │   └── _internal_utils.py  (50 líneas)
│   │   │   │   │   │   │   └── __version__.py  (14 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 resolvelib
│   │   │   │   │   │   │   └── providers.py  (196 líneas)
│   │   │   │   │   │   │   └── reporters.py  (55 líneas)
│   │   │   │   │   │   │   └── structs.py  (209 líneas)
│   │   │   │   │   │   │   📂 resolvers
│   │   │   │   │   │   │   │   └── abstract.py  (47 líneas)
│   │   │   │   │   │   │   │   └── criterion.py  (48 líneas)
│   │   │   │   │   │   │   │   └── exceptions.py  (57 líneas)
│   │   │   │   │   │   │   │   └── resolution.py  (622 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 rich
│   │   │   │   │   │   │   └── abc.py  (33 líneas)
│   │   │   │   │   │   │   └── align.py  (306 líneas)
│   │   │   │   │   │   │   └── ansi.py  (241 líneas)
│   │   │   │   │   │   │   └── bar.py  (93 líneas)
│   │   │   │   │   │   │   └── box.py  (474 líneas)
│   │   │   │   │   │   │   └── cells.py  (174 líneas)
│   │   │   │   │   │   │   └── color.py  (621 líneas)
│   │   │   │   │   │   │   └── color_triplet.py  (38 líneas)
│   │   │   │   │   │   │   └── columns.py  (187 líneas)
│   │   │   │   │   │   │   └── console.py  (2680 líneas)
│   │   │   │   │   │   │   └── constrain.py  (37 líneas)
│   │   │   │   │   │   │   └── containers.py  (167 líneas)
│   │   │   │   │   │   │   └── control.py  (219 líneas)
│   │   │   │   │   │   │   └── default_styles.py  (193 líneas)
│   │   │   │   │   │   │   └── diagnose.py  (39 líneas)
│   │   │   │   │   │   │   └── emoji.py  (91 líneas)
│   │   │   │   │   │   │   └── errors.py  (34 líneas)
│   │   │   │   │   │   │   └── filesize.py  (88 líneas)
│   │   │   │   │   │   │   └── file_proxy.py  (57 líneas)
│   │   │   │   │   │   │   └── highlighter.py  (232 líneas)
│   │   │   │   │   │   │   └── json.py  (139 líneas)
│   │   │   │   │   │   │   └── jupyter.py  (101 líneas)
│   │   │   │   │   │   │   └── layout.py  (442 líneas)
│   │   │   │   │   │   │   └── live.py  (400 líneas)
│   │   │   │   │   │   │   └── live_render.py  (106 líneas)
│   │   │   │   │   │   │   └── logging.py  (297 líneas)
│   │   │   │   │   │   │   └── markup.py  (251 líneas)
│   │   │   │   │   │   │   └── measure.py  (151 líneas)
│   │   │   │   │   │   │   └── padding.py  (141 líneas)
│   │   │   │   │   │   │   └── pager.py  (34 líneas)
│   │   │   │   │   │   │   └── palette.py  (100 líneas)
│   │   │   │   │   │   │   └── panel.py  (317 líneas)
│   │   │   │   │   │   │   └── pretty.py  (1016 líneas)
│   │   │   │   │   │   │   └── progress.py  (1715 líneas)
│   │   │   │   │   │   │   └── progress_bar.py  (223 líneas)
│   │   │   │   │   │   │   └── prompt.py  (400 líneas)
│   │   │   │   │   │   │   └── protocol.py  (42 líneas)
│   │   │   │   │   │   │   └── region.py  (10 líneas)
│   │   │   │   │   │   │   └── repr.py  (149 líneas)
│   │   │   │   │   │   │   └── rule.py  (130 líneas)
│   │   │   │   │   │   │   └── scope.py  (86 líneas)
│   │   │   │   │   │   │   └── screen.py  (54 líneas)
│   │   │   │   │   │   │   └── segment.py  (752 líneas)
│   │   │   │   │   │   │   └── spinner.py  (132 líneas)
│   │   │   │   │   │   │   └── status.py  (131 líneas)
│   │   │   │   │   │   │   └── style.py  (796 líneas)
│   │   │   │   │   │   │   └── styled.py  (42 líneas)
│   │   │   │   │   │   │   └── syntax.py  (985 líneas)
│   │   │   │   │   │   │   └── table.py  (1006 líneas)
│   │   │   │   │   │   │   └── terminal_theme.py  (153 líneas)
│   │   │   │   │   │   │   └── text.py  (1361 líneas)
│   │   │   │   │   │   │   └── theme.py  (115 líneas)
│   │   │   │   │   │   │   └── themes.py  (5 líneas)
│   │   │   │   │   │   │   └── traceback.py  (899 líneas)
│   │   │   │   │   │   │   └── tree.py  (257 líneas)
│   │   │   │   │   │   │   └── _cell_widths.py  (454 líneas)
│   │   │   │   │   │   │   └── _emoji_codes.py  (3610 líneas)
│   │   │   │   │   │   │   └── _emoji_replace.py  (32 líneas)
│   │   │   │   │   │   │   └── _export_format.py  (76 líneas)
│   │   │   │   │   │   │   └── _extension.py  (10 líneas)
│   │   │   │   │   │   │   └── _fileno.py  (24 líneas)
│   │   │   │   │   │   │   └── _inspect.py  (268 líneas)
│   │   │   │   │   │   │   └── _log_render.py  (94 líneas)
│   │   │   │   │   │   │   └── _loop.py  (43 líneas)
│   │   │   │   │   │   │   └── _null_file.py  (69 líneas)
│   │   │   │   │   │   │   └── _palettes.py  (309 líneas)
│   │   │   │   │   │   │   └── _pick.py  (17 líneas)
│   │   │   │   │   │   │   └── _ratio.py  (153 líneas)
│   │   │   │   │   │   │   └── _spinners.py  (482 líneas)
│   │   │   │   │   │   │   └── _stack.py  (16 líneas)
│   │   │   │   │   │   │   └── _timer.py  (19 líneas)
│   │   │   │   │   │   │   └── _win32_console.py  (661 líneas)
│   │   │   │   │   │   │   └── _windows.py  (71 líneas)
│   │   │   │   │   │   │   └── _windows_renderer.py  (56 líneas)
│   │   │   │   │   │   │   └── _wrap.py  (93 líneas)
│   │   │   │   │   │   │   └── __main__.py  (245 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 tomli
│   │   │   │   │   │   │   └── _parser.py  (770 líneas)
│   │   │   │   │   │   │   └── _re.py  (112 líneas)
│   │   │   │   │   │   │   └── _types.py  (10 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 tomli_w
│   │   │   │   │   │   │   └── _writer.py  (229 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 truststore
│   │   │   │   │   │   │   └── _api.py  (333 líneas)
│   │   │   │   │   │   │   └── _macos.py  (571 líneas)
│   │   │   │   │   │   │   └── _openssl.py  (66 líneas)
│   │   │   │   │   │   │   └── _ssl_constants.py  (31 líneas)
│   │   │   │   │   │   │   └── _windows.py  (567 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 urllib3
│   │   │   │   │   │   │   └── connection.py  (572 líneas)
│   │   │   │   │   │   │   └── connectionpool.py  (1140 líneas)
│   │   │   │   │   │   │   └── exceptions.py  (323 líneas)
│   │   │   │   │   │   │   └── fields.py  (274 líneas)
│   │   │   │   │   │   │   └── filepost.py  (98 líneas)
│   │   │   │   │   │   │   └── poolmanager.py  (540 líneas)
│   │   │   │   │   │   │   └── request.py  (191 líneas)
│   │   │   │   │   │   │   └── response.py  (879 líneas)
│   │   │   │   │   │   │   └── _collections.py  (355 líneas)
│   │   │   │   │   │   │   └── _version.py  (2 líneas)
│   │   │   │   │   │   │   📂 contrib
│   │   │   │   │   │   │   │   └── appengine.py  (314 líneas)
│   │   │   │   │   │   │   │   └── ntlmpool.py  (130 líneas)
│   │   │   │   │   │   │   │   └── pyopenssl.py  (518 líneas)
│   │   │   │   │   │   │   │   └── securetransport.py  (920 líneas)
│   │   │   │   │   │   │   │   └── socks.py  (216 líneas)
│   │   │   │   │   │   │   │   └── _appengine_environ.py  (36 líneas)
│   │   │   │   │   │   │   │   📂 _securetransport
│   │   │   │   │   │   │   │   │   └── bindings.py  (519 líneas)
│   │   │   │   │   │   │   │   │   └── low_level.py  (397 líneas)
│   │   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 packages
│   │   │   │   │   │   │   │   └── six.py  (1076 líneas)
│   │   │   │   │   │   │   │   📂 backports
│   │   │   │   │   │   │   │   │   └── makefile.py  (51 líneas)
│   │   │   │   │   │   │   │   │   └── weakref_finalize.py  (155 líneas)
│   │   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 util
│   │   │   │   │   │   │   │   └── connection.py  (149 líneas)
│   │   │   │   │   │   │   │   └── proxy.py  (57 líneas)
│   │   │   │   │   │   │   │   └── queue.py  (22 líneas)
│   │   │   │   │   │   │   │   └── request.py  (137 líneas)
│   │   │   │   │   │   │   │   └── response.py  (107 líneas)
│   │   │   │   │   │   │   │   └── retry.py  (622 líneas)
│   │   │   │   │   │   │   │   └── ssltransport.py  (221 líneas)
│   │   │   │   │   │   │   │   └── ssl_.py  (504 líneas)
│   │   │   │   │   │   │   │   └── ssl_match_hostname.py  (159 líneas)
│   │   │   │   │   │   │   │   └── timeout.py  (271 líneas)
│   │   │   │   │   │   │   │   └── url.py  (435 líneas)
│   │   │   │   │   │   │   │   └── wait.py  (152 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   📂 __pycache__
│   │   │   │   📂 pip-25.2.dist-info
│   │   │   │   │   📂 licenses
│   │   │   │   │   │   📂 src
│   │   │   │   │   │   │   📂 pip
│   │   │   │   │   │   │   │   📂 _vendor
│   │   │   │   │   │   │   │   │   📂 cachecontrol
│   │   │   │   │   │   │   │   │   📂 certifi
│   │   │   │   │   │   │   │   │   📂 dependency_groups
│   │   │   │   │   │   │   │   │   📂 distlib
│   │   │   │   │   │   │   │   │   📂 distro
│   │   │   │   │   │   │   │   │   📂 idna
│   │   │   │   │   │   │   │   │   📂 msgpack
│   │   │   │   │   │   │   │   │   📂 packaging
│   │   │   │   │   │   │   │   │   📂 pkg_resources
│   │   │   │   │   │   │   │   │   📂 platformdirs
│   │   │   │   │   │   │   │   │   📂 pygments
│   │   │   │   │   │   │   │   │   📂 pyproject_hooks
│   │   │   │   │   │   │   │   │   📂 requests
│   │   │   │   │   │   │   │   │   📂 resolvelib
│   │   │   │   │   │   │   │   │   📂 rich
│   │   │   │   │   │   │   │   │   📂 tomli
│   │   │   │   │   │   │   │   │   📂 tomli_w
│   │   │   │   │   │   │   │   │   📂 truststore
│   │   │   │   │   │   │   │   │   📂 urllib3
│   │   📂 Scripts
│   📂 assets
│   │   📂 iconos
│   │   📂 imágenes_perfiles
│   │   📂 logos
│   📂 config
│   │   └── settings.py  (0 líneas)
│   📂 controllers
│   │   └── clientes_controller.py  (85 líneas)
│   │   └── cortes_controller.py  (0 líneas)
│   │   └── detalle_presupuesto_controller.py  (59 líneas)
│   │   └── facturas_controller.py  (86 líneas)
│   │   └── materiales_controller.py  (92 líneas)
│   │   └── presupuestos_controller.py  (97 líneas)
│   │   └── productos_controller.py  (94 líneas)
│   │   └── proveedores_controller.py  (90 líneas)
│   │   └── usuarios_controller.py  (102 líneas)
│   │   └── ventas_controller.py  (118 líneas)
│   │   📂 __pycache__
│   📂 dao
│   │   └── auditoria_dao.py  (45 líneas)
│   │   └── base_dao.py  (35 líneas)
│   │   └── cliente_dao.py  (62 líneas)
│   │   └── configuracionSistema_dao.py  (14 líneas)
│   │   └── dao_map.py  (27 líneas)
│   │   └── detalle_presupuesto_dao.py  (74 líneas)
│   │   └── facturas_dao.py  (56 líneas)
│   │   └── factura_dao.py  (46 líneas)
│   │   └── material_dao.py  (47 líneas)
│   │   └── presupuesto_dao.py  (46 líneas)
│   │   └── producto_dao.py  (48 líneas)
│   │   └── proveedor_dao.py  (41 líneas)
│   │   └── usuario_dao.py  (64 líneas)
│   │   └── venta_dao.py  (67 líneas)
│   │   └── __initt__.py  (0 líneas)
│   📂 database
│   │   └── db_connection.py  (7 líneas)
│   │   └── db_init.py  (189 líneas)
│   │   └── db_utils.py  (83 líneas)
│   │   📂 __pycache__
│   📂 docs
│   📂 IU
│   │   📂 configuraciones
│   │   │   └── configuracio_sistema.py  (30 líneas)
│   │   📂 formularios
│   │   │   └── clientes_view.py  (79 líneas)
│   │   │   └── cortes_view.py  (0 líneas)
│   │   │   └── dashboard_view.py  (156 líneas)
│   │   │   └── facturas_view.py  (46 líneas)
│   │   │   └── login_view.py  (250 líneas)
│   │   │   └── materiales_view.py  (106 líneas)
│   │   │   └── presupuestos_view.py  (132 líneas)
│   │   │   └── productos_view.py  (106 líneas)
│   │   │   └── proveedores_view.py  (77 líneas)
│   │   │   └── reportes_view.py  (68 líneas)
│   │   │   └── usuarios_view.py  (171 líneas)
│   │   │   └── ventas_view.py  (38 líneas)
│   │   │   📂 __pycache__
│   │   📂 Paneles
│   │   │   └── botones.py  (100 líneas)
│   │   │   └── panel_progreso.py  (106 líneas)
│   │   │   └── progreso_tareas.py  (109 líneas)
│   │   │   └── table_scroll.py  (43 líneas)
│   │   📂 __pycache__
│   📂 logs
│   📂 models
│   │   └── auditoria.py  (7 líneas)
│   │   └── clientes.py  (10 líneas)
│   │   └── cortes_mcp.py  (45 líneas)
│   │   └── detalle_presupuesto.py  (18 líneas)
│   │   └── facturas.py  (7 líneas)
│   │   └── materiales.py  (12 líneas)
│   │   └── presupuestos.py  (7 líneas)
│   │   └── productos.py  (14 líneas)
│   │   └── proveedores.py  (11 líneas)
│   │   └── usuarios.py  (30 líneas)
│   │   └── ventas.py  (6 líneas)
│   │   📂 __pycache__
│   📂 scripts
│   │   └── analizar_iu.py  (32 líneas)
│   │   └── backup_db.py  (19 líneas)
│   │   └── cargar_tareas_sistema.py  (31 líneas)
│   │   └── crear_admin.py  (43 líneas)
│   │   └── detectar_import_view.py  (16 líneas)
│   │   └── generar_README.py  (96 líneas)
│   │   └── seed_data.py  (30 líneas)
│   │   └── update_prices.py  (24 líneas)
│   │   📂 __pycache__
│   📂 utils
│   │   └── auditoria.py  (27 líneas)
│   │   └── excel_generator.py  (0 líneas)
│   │   └── export_facturas.py  (81 líneas)
│   │   └── export_utils.py  (58 líneas)
│   │   └── hash_utils.py  (0 líneas)
│   │   └── helpers.py  (0 líneas)
│   │   └── layout_manager.py  (17 líneas)
│   │   └── pdf_generator.py  (0 líneas)
│   │   └── styles.py  (0 líneas)
│   │   └── updater.py  (0 líneas)
│   │   └── validation.py  (0 líneas)
│   │   📂 __pycache__
│   📂 venv
│   │   📂 Include
│   │   📂 Lib
│   │   │   📂 site-packages
│   │   │   │   📂 pip
│   │   │   │   │   └── __main__.py  (24 líneas)
│   │   │   │   │   └── __pip-runner__.py  (50 líneas)
│   │   │   │   │   📂 _internal
│   │   │   │   │   │   └── build_env.py  (349 líneas)
│   │   │   │   │   │   └── cache.py  (291 líneas)
│   │   │   │   │   │   └── configuration.py  (397 líneas)
│   │   │   │   │   │   └── exceptions.py  (881 líneas)
│   │   │   │   │   │   └── main.py  (12 líneas)
│   │   │   │   │   │   └── pyproject.py  (182 líneas)
│   │   │   │   │   │   └── self_outdated_check.py  (254 líneas)
│   │   │   │   │   │   └── wheel_builder.py  (334 líneas)
│   │   │   │   │   │   📂 cli
│   │   │   │   │   │   │   └── autocompletion.py  (184 líneas)
│   │   │   │   │   │   │   └── base_command.py  (244 líneas)
│   │   │   │   │   │   │   └── cmdoptions.py  (1138 líneas)
│   │   │   │   │   │   │   └── command_context.py  (28 líneas)
│   │   │   │   │   │   │   └── index_command.py  (175 líneas)
│   │   │   │   │   │   │   └── main.py  (80 líneas)
│   │   │   │   │   │   │   └── main_parser.py  (134 líneas)
│   │   │   │   │   │   │   └── parser.py  (298 líneas)
│   │   │   │   │   │   │   └── progress_bars.py  (151 líneas)
│   │   │   │   │   │   │   └── req_command.py  (351 líneas)
│   │   │   │   │   │   │   └── spinners.py  (235 líneas)
│   │   │   │   │   │   │   └── status_codes.py  (6 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 commands
│   │   │   │   │   │   │   └── cache.py  (231 líneas)
│   │   │   │   │   │   │   └── check.py  (66 líneas)
│   │   │   │   │   │   │   └── completion.py  (135 líneas)
│   │   │   │   │   │   │   └── configuration.py  (288 líneas)
│   │   │   │   │   │   │   └── debug.py  (203 líneas)
│   │   │   │   │   │   │   └── download.py  (145 líneas)
│   │   │   │   │   │   │   └── freeze.py  (107 líneas)
│   │   │   │   │   │   │   └── hash.py  (58 líneas)
│   │   │   │   │   │   │   └── help.py  (40 líneas)
│   │   │   │   │   │   │   └── index.py  (159 líneas)
│   │   │   │   │   │   │   └── inspect.py  (92 líneas)
│   │   │   │   │   │   │   └── install.py  (798 líneas)
│   │   │   │   │   │   │   └── list.py  (400 líneas)
│   │   │   │   │   │   │   └── lock.py  (170 líneas)
│   │   │   │   │   │   │   └── search.py  (178 líneas)
│   │   │   │   │   │   │   └── show.py  (231 líneas)
│   │   │   │   │   │   │   └── uninstall.py  (113 líneas)
│   │   │   │   │   │   │   └── wheel.py  (181 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 distributions
│   │   │   │   │   │   │   └── base.py  (55 líneas)
│   │   │   │   │   │   │   └── installed.py  (33 líneas)
│   │   │   │   │   │   │   └── sdist.py  (165 líneas)
│   │   │   │   │   │   │   └── wheel.py  (44 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 index
│   │   │   │   │   │   │   └── collector.py  (489 líneas)
│   │   │   │   │   │   │   └── package_finder.py  (1059 líneas)
│   │   │   │   │   │   │   └── sources.py  (287 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 locations
│   │   │   │   │   │   │   └── base.py  (82 líneas)
│   │   │   │   │   │   │   └── _distutils.py  (173 líneas)
│   │   │   │   │   │   │   └── _sysconfig.py  (215 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 metadata
│   │   │   │   │   │   │   └── base.py  (685 líneas)
│   │   │   │   │   │   │   └── pkg_resources.py  (298 líneas)
│   │   │   │   │   │   │   └── _json.py  (87 líneas)
│   │   │   │   │   │   │   📂 importlib
│   │   │   │   │   │   │   │   └── _compat.py  (87 líneas)
│   │   │   │   │   │   │   │   └── _dists.py  (223 líneas)
│   │   │   │   │   │   │   │   └── _envs.py  (143 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 models
│   │   │   │   │   │   │   └── candidate.py  (25 líneas)
│   │   │   │   │   │   │   └── direct_url.py  (227 líneas)
│   │   │   │   │   │   │   └── format_control.py  (78 líneas)
│   │   │   │   │   │   │   └── index.py  (28 líneas)
│   │   │   │   │   │   │   └── installation_report.py  (57 líneas)
│   │   │   │   │   │   │   └── link.py  (613 líneas)
│   │   │   │   │   │   │   └── pylock.py  (188 líneas)
│   │   │   │   │   │   │   └── scheme.py  (25 líneas)
│   │   │   │   │   │   │   └── search_scope.py  (126 líneas)
│   │   │   │   │   │   │   └── selection_prefs.py  (53 líneas)
│   │   │   │   │   │   │   └── target_python.py  (122 líneas)
│   │   │   │   │   │   │   └── wheel.py  (141 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 network
│   │   │   │   │   │   │   └── auth.py  (564 líneas)
│   │   │   │   │   │   │   └── cache.py  (133 líneas)
│   │   │   │   │   │   │   └── download.py  (342 líneas)
│   │   │   │   │   │   │   └── lazy_wheel.py  (213 líneas)
│   │   │   │   │   │   │   └── session.py  (528 líneas)
│   │   │   │   │   │   │   └── utils.py  (98 líneas)
│   │   │   │   │   │   │   └── xmlrpc.py  (61 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 operations
│   │   │   │   │   │   │   └── check.py  (175 líneas)
│   │   │   │   │   │   │   └── freeze.py  (259 líneas)
│   │   │   │   │   │   │   └── prepare.py  (742 líneas)
│   │   │   │   │   │   │   📂 build
│   │   │   │   │   │   │   │   └── build_tracker.py  (140 líneas)
│   │   │   │   │   │   │   │   └── metadata.py  (38 líneas)
│   │   │   │   │   │   │   │   └── metadata_editable.py  (41 líneas)
│   │   │   │   │   │   │   │   └── metadata_legacy.py  (73 líneas)
│   │   │   │   │   │   │   │   └── wheel.py  (38 líneas)
│   │   │   │   │   │   │   │   └── wheel_editable.py  (47 líneas)
│   │   │   │   │   │   │   │   └── wheel_legacy.py  (119 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 install
│   │   │   │   │   │   │   │   └── editable_legacy.py  (48 líneas)
│   │   │   │   │   │   │   │   └── wheel.py  (746 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 req
│   │   │   │   │   │   │   └── constructors.py  (562 líneas)
│   │   │   │   │   │   │   └── req_dependency_group.py  (75 líneas)
│   │   │   │   │   │   │   └── req_file.py  (620 líneas)
│   │   │   │   │   │   │   └── req_install.py  (937 líneas)
│   │   │   │   │   │   │   └── req_set.py  (81 líneas)
│   │   │   │   │   │   │   └── req_uninstall.py  (639 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 resolution
│   │   │   │   │   │   │   └── base.py  (20 líneas)
│   │   │   │   │   │   │   📂 legacy
│   │   │   │   │   │   │   │   └── resolver.py  (598 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 resolvelib
│   │   │   │   │   │   │   │   └── base.py  (142 líneas)
│   │   │   │   │   │   │   │   └── candidates.py  (582 líneas)
│   │   │   │   │   │   │   │   └── factory.py  (814 líneas)
│   │   │   │   │   │   │   │   └── found_candidates.py  (166 líneas)
│   │   │   │   │   │   │   │   └── provider.py  (276 líneas)
│   │   │   │   │   │   │   │   └── reporter.py  (85 líneas)
│   │   │   │   │   │   │   │   └── requirements.py  (247 líneas)
│   │   │   │   │   │   │   │   └── resolver.py  (336 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 utils
│   │   │   │   │   │   │   └── appdirs.py  (52 líneas)
│   │   │   │   │   │   │   └── compat.py  (85 líneas)
│   │   │   │   │   │   │   └── compatibility_tags.py  (201 líneas)
│   │   │   │   │   │   │   └── datetime.py  (10 líneas)
│   │   │   │   │   │   │   └── deprecation.py  (126 líneas)
│   │   │   │   │   │   │   └── direct_url_helpers.py  (87 líneas)
│   │   │   │   │   │   │   └── egg_link.py  (81 líneas)
│   │   │   │   │   │   │   └── entrypoints.py  (88 líneas)
│   │   │   │   │   │   │   └── filesystem.py  (152 líneas)
│   │   │   │   │   │   │   └── filetypes.py  (24 líneas)
│   │   │   │   │   │   │   └── glibc.py  (102 líneas)
│   │   │   │   │   │   │   └── hashes.py  (150 líneas)
│   │   │   │   │   │   │   └── logging.py  (364 líneas)
│   │   │   │   │   │   │   └── misc.py  (765 líneas)
│   │   │   │   │   │   │   └── packaging.py  (44 líneas)
│   │   │   │   │   │   │   └── retry.py  (45 líneas)
│   │   │   │   │   │   │   └── setuptools_build.py  (149 líneas)
│   │   │   │   │   │   │   └── subprocess.py  (248 líneas)
│   │   │   │   │   │   │   └── temp_dir.py  (294 líneas)
│   │   │   │   │   │   │   └── unpacking.py  (337 líneas)
│   │   │   │   │   │   │   └── urls.py  (55 líneas)
│   │   │   │   │   │   │   └── virtualenv.py  (105 líneas)
│   │   │   │   │   │   │   └── wheel.py  (132 líneas)
│   │   │   │   │   │   │   └── _jaraco_text.py  (109 líneas)
│   │   │   │   │   │   │   └── _log.py  (38 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 vcs
│   │   │   │   │   │   │   └── bazaar.py  (130 líneas)
│   │   │   │   │   │   │   └── git.py  (571 líneas)
│   │   │   │   │   │   │   └── mercurial.py  (186 líneas)
│   │   │   │   │   │   │   └── subversion.py  (335 líneas)
│   │   │   │   │   │   │   └── versioncontrol.py  (693 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   📂 _vendor
│   │   │   │   │   │   📂 cachecontrol
│   │   │   │   │   │   │   └── adapter.py  (168 líneas)
│   │   │   │   │   │   │   └── cache.py  (75 líneas)
│   │   │   │   │   │   │   └── controller.py  (511 líneas)
│   │   │   │   │   │   │   └── filewrapper.py  (119 líneas)
│   │   │   │   │   │   │   └── heuristics.py  (157 líneas)
│   │   │   │   │   │   │   └── serialize.py  (146 líneas)
│   │   │   │   │   │   │   └── wrapper.py  (43 líneas)
│   │   │   │   │   │   │   └── _cmd.py  (70 líneas)
│   │   │   │   │   │   │   📂 caches
│   │   │   │   │   │   │   │   └── file_cache.py  (145 líneas)
│   │   │   │   │   │   │   │   └── redis_cache.py  (48 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 certifi
│   │   │   │   │   │   │   └── core.py  (83 líneas)
│   │   │   │   │   │   │   └── __main__.py  (12 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 dependency_groups
│   │   │   │   │   │   │   └── _implementation.py  (209 líneas)
│   │   │   │   │   │   │   └── _lint_dependency_groups.py  (59 líneas)
│   │   │   │   │   │   │   └── _pip_wrapper.py  (62 líneas)
│   │   │   │   │   │   │   └── _toml_compat.py  (9 líneas)
│   │   │   │   │   │   │   └── __main__.py  (65 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 distlib
│   │   │   │   │   │   │   └── compat.py  (1137 líneas)
│   │   │   │   │   │   │   └── resources.py  (358 líneas)
│   │   │   │   │   │   │   └── scripts.py  (447 líneas)
│   │   │   │   │   │   │   └── util.py  (1984 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 distro
│   │   │   │   │   │   │   └── distro.py  (1403 líneas)
│   │   │   │   │   │   │   └── __main__.py  (4 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 idna
│   │   │   │   │   │   │   └── codec.py  (122 líneas)
│   │   │   │   │   │   │   └── compat.py  (15 líneas)
│   │   │   │   │   │   │   └── core.py  (437 líneas)
│   │   │   │   │   │   │   └── idnadata.py  (4243 líneas)
│   │   │   │   │   │   │   └── intranges.py  (57 líneas)
│   │   │   │   │   │   │   └── package_data.py  (1 líneas)
│   │   │   │   │   │   │   └── uts46data.py  (8681 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 msgpack
│   │   │   │   │   │   │   └── exceptions.py  (48 líneas)
│   │   │   │   │   │   │   └── ext.py  (170 líneas)
│   │   │   │   │   │   │   └── fallback.py  (929 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 packaging
│   │   │   │   │   │   │   └── markers.py  (362 líneas)
│   │   │   │   │   │   │   └── metadata.py  (862 líneas)
│   │   │   │   │   │   │   └── requirements.py  (91 líneas)
│   │   │   │   │   │   │   └── specifiers.py  (1019 líneas)
│   │   │   │   │   │   │   └── tags.py  (656 líneas)
│   │   │   │   │   │   │   └── utils.py  (163 líneas)
│   │   │   │   │   │   │   └── version.py  (582 líneas)
│   │   │   │   │   │   │   └── _elffile.py  (109 líneas)
│   │   │   │   │   │   │   └── _manylinux.py  (262 líneas)
│   │   │   │   │   │   │   └── _musllinux.py  (85 líneas)
│   │   │   │   │   │   │   └── _parser.py  (353 líneas)
│   │   │   │   │   │   │   └── _structures.py  (61 líneas)
│   │   │   │   │   │   │   └── _tokenizer.py  (195 líneas)
│   │   │   │   │   │   │   📂 licenses
│   │   │   │   │   │   │   │   └── _spdx.py  (759 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 pkg_resources
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 platformdirs
│   │   │   │   │   │   │   └── android.py  (249 líneas)
│   │   │   │   │   │   │   └── api.py  (299 líneas)
│   │   │   │   │   │   │   └── macos.py  (144 líneas)
│   │   │   │   │   │   │   └── unix.py  (272 líneas)
│   │   │   │   │   │   │   └── version.py  (21 líneas)
│   │   │   │   │   │   │   └── windows.py  (272 líneas)
│   │   │   │   │   │   │   └── __main__.py  (55 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 pygments
│   │   │   │   │   │   │   └── console.py  (70 líneas)
│   │   │   │   │   │   │   └── filter.py  (70 líneas)
│   │   │   │   │   │   │   └── formatter.py  (129 líneas)
│   │   │   │   │   │   │   └── lexer.py  (963 líneas)
│   │   │   │   │   │   │   └── modeline.py  (43 líneas)
│   │   │   │   │   │   │   └── plugin.py  (72 líneas)
│   │   │   │   │   │   │   └── regexopt.py  (91 líneas)
│   │   │   │   │   │   │   └── scanner.py  (104 líneas)
│   │   │   │   │   │   │   └── sphinxext.py  (247 líneas)
│   │   │   │   │   │   │   └── style.py  (203 líneas)
│   │   │   │   │   │   │   └── token.py  (214 líneas)
│   │   │   │   │   │   │   └── unistring.py  (153 líneas)
│   │   │   │   │   │   │   └── util.py  (324 líneas)
│   │   │   │   │   │   │   └── __main__.py  (17 líneas)
│   │   │   │   │   │   │   📂 filters
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 formatters
│   │   │   │   │   │   │   │   └── _mapping.py  (23 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 lexers
│   │   │   │   │   │   │   │   └── python.py  (1201 líneas)
│   │   │   │   │   │   │   │   └── _mapping.py  (602 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 styles
│   │   │   │   │   │   │   │   └── _mapping.py  (54 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 pyproject_hooks
│   │   │   │   │   │   │   └── _impl.py  (410 líneas)
│   │   │   │   │   │   │   📂 _in_process
│   │   │   │   │   │   │   │   └── _in_process.py  (389 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 requests
│   │   │   │   │   │   │   └── adapters.py  (719 líneas)
│   │   │   │   │   │   │   └── api.py  (157 líneas)
│   │   │   │   │   │   │   └── auth.py  (314 líneas)
│   │   │   │   │   │   │   └── certs.py  (17 líneas)
│   │   │   │   │   │   │   └── compat.py  (90 líneas)
│   │   │   │   │   │   │   └── cookies.py  (561 líneas)
│   │   │   │   │   │   │   └── exceptions.py  (151 líneas)
│   │   │   │   │   │   │   └── help.py  (127 líneas)
│   │   │   │   │   │   │   └── hooks.py  (33 líneas)
│   │   │   │   │   │   │   └── models.py  (1039 líneas)
│   │   │   │   │   │   │   └── packages.py  (25 líneas)
│   │   │   │   │   │   │   └── sessions.py  (831 líneas)
│   │   │   │   │   │   │   └── status_codes.py  (128 líneas)
│   │   │   │   │   │   │   └── structures.py  (99 líneas)
│   │   │   │   │   │   │   └── utils.py  (1086 líneas)
│   │   │   │   │   │   │   └── _internal_utils.py  (50 líneas)
│   │   │   │   │   │   │   └── __version__.py  (14 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 resolvelib
│   │   │   │   │   │   │   └── providers.py  (196 líneas)
│   │   │   │   │   │   │   └── reporters.py  (55 líneas)
│   │   │   │   │   │   │   └── structs.py  (209 líneas)
│   │   │   │   │   │   │   📂 resolvers
│   │   │   │   │   │   │   │   └── abstract.py  (47 líneas)
│   │   │   │   │   │   │   │   └── criterion.py  (48 líneas)
│   │   │   │   │   │   │   │   └── exceptions.py  (57 líneas)
│   │   │   │   │   │   │   │   └── resolution.py  (622 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 rich
│   │   │   │   │   │   │   └── abc.py  (33 líneas)
│   │   │   │   │   │   │   └── align.py  (306 líneas)
│   │   │   │   │   │   │   └── ansi.py  (241 líneas)
│   │   │   │   │   │   │   └── bar.py  (93 líneas)
│   │   │   │   │   │   │   └── box.py  (474 líneas)
│   │   │   │   │   │   │   └── cells.py  (174 líneas)
│   │   │   │   │   │   │   └── color.py  (621 líneas)
│   │   │   │   │   │   │   └── color_triplet.py  (38 líneas)
│   │   │   │   │   │   │   └── columns.py  (187 líneas)
│   │   │   │   │   │   │   └── console.py  (2680 líneas)
│   │   │   │   │   │   │   └── constrain.py  (37 líneas)
│   │   │   │   │   │   │   └── containers.py  (167 líneas)
│   │   │   │   │   │   │   └── control.py  (219 líneas)
│   │   │   │   │   │   │   └── default_styles.py  (193 líneas)
│   │   │   │   │   │   │   └── diagnose.py  (39 líneas)
│   │   │   │   │   │   │   └── emoji.py  (91 líneas)
│   │   │   │   │   │   │   └── errors.py  (34 líneas)
│   │   │   │   │   │   │   └── filesize.py  (88 líneas)
│   │   │   │   │   │   │   └── file_proxy.py  (57 líneas)
│   │   │   │   │   │   │   └── highlighter.py  (232 líneas)
│   │   │   │   │   │   │   └── json.py  (139 líneas)
│   │   │   │   │   │   │   └── jupyter.py  (101 líneas)
│   │   │   │   │   │   │   └── layout.py  (442 líneas)
│   │   │   │   │   │   │   └── live.py  (400 líneas)
│   │   │   │   │   │   │   └── live_render.py  (106 líneas)
│   │   │   │   │   │   │   └── logging.py  (297 líneas)
│   │   │   │   │   │   │   └── markup.py  (251 líneas)
│   │   │   │   │   │   │   └── measure.py  (151 líneas)
│   │   │   │   │   │   │   └── padding.py  (141 líneas)
│   │   │   │   │   │   │   └── pager.py  (34 líneas)
│   │   │   │   │   │   │   └── palette.py  (100 líneas)
│   │   │   │   │   │   │   └── panel.py  (317 líneas)
│   │   │   │   │   │   │   └── pretty.py  (1016 líneas)
│   │   │   │   │   │   │   └── progress.py  (1715 líneas)
│   │   │   │   │   │   │   └── progress_bar.py  (223 líneas)
│   │   │   │   │   │   │   └── prompt.py  (400 líneas)
│   │   │   │   │   │   │   └── protocol.py  (42 líneas)
│   │   │   │   │   │   │   └── region.py  (10 líneas)
│   │   │   │   │   │   │   └── repr.py  (149 líneas)
│   │   │   │   │   │   │   └── rule.py  (130 líneas)
│   │   │   │   │   │   │   └── scope.py  (86 líneas)
│   │   │   │   │   │   │   └── screen.py  (54 líneas)
│   │   │   │   │   │   │   └── segment.py  (752 líneas)
│   │   │   │   │   │   │   └── spinner.py  (132 líneas)
│   │   │   │   │   │   │   └── status.py  (131 líneas)
│   │   │   │   │   │   │   └── style.py  (796 líneas)
│   │   │   │   │   │   │   └── styled.py  (42 líneas)
│   │   │   │   │   │   │   └── syntax.py  (985 líneas)
│   │   │   │   │   │   │   └── table.py  (1006 líneas)
│   │   │   │   │   │   │   └── terminal_theme.py  (153 líneas)
│   │   │   │   │   │   │   └── text.py  (1361 líneas)
│   │   │   │   │   │   │   └── theme.py  (115 líneas)
│   │   │   │   │   │   │   └── themes.py  (5 líneas)
│   │   │   │   │   │   │   └── traceback.py  (899 líneas)
│   │   │   │   │   │   │   └── tree.py  (257 líneas)
│   │   │   │   │   │   │   └── _cell_widths.py  (454 líneas)
│   │   │   │   │   │   │   └── _emoji_codes.py  (3610 líneas)
│   │   │   │   │   │   │   └── _emoji_replace.py  (32 líneas)
│   │   │   │   │   │   │   └── _export_format.py  (76 líneas)
│   │   │   │   │   │   │   └── _extension.py  (10 líneas)
│   │   │   │   │   │   │   └── _fileno.py  (24 líneas)
│   │   │   │   │   │   │   └── _inspect.py  (268 líneas)
│   │   │   │   │   │   │   └── _log_render.py  (94 líneas)
│   │   │   │   │   │   │   └── _loop.py  (43 líneas)
│   │   │   │   │   │   │   └── _null_file.py  (69 líneas)
│   │   │   │   │   │   │   └── _palettes.py  (309 líneas)
│   │   │   │   │   │   │   └── _pick.py  (17 líneas)
│   │   │   │   │   │   │   └── _ratio.py  (153 líneas)
│   │   │   │   │   │   │   └── _spinners.py  (482 líneas)
│   │   │   │   │   │   │   └── _stack.py  (16 líneas)
│   │   │   │   │   │   │   └── _timer.py  (19 líneas)
│   │   │   │   │   │   │   └── _win32_console.py  (661 líneas)
│   │   │   │   │   │   │   └── _windows.py  (71 líneas)
│   │   │   │   │   │   │   └── _windows_renderer.py  (56 líneas)
│   │   │   │   │   │   │   └── _wrap.py  (93 líneas)
│   │   │   │   │   │   │   └── __main__.py  (245 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 tomli
│   │   │   │   │   │   │   └── _parser.py  (770 líneas)
│   │   │   │   │   │   │   └── _re.py  (112 líneas)
│   │   │   │   │   │   │   └── _types.py  (10 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 tomli_w
│   │   │   │   │   │   │   └── _writer.py  (229 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 truststore
│   │   │   │   │   │   │   └── _api.py  (333 líneas)
│   │   │   │   │   │   │   └── _macos.py  (571 líneas)
│   │   │   │   │   │   │   └── _openssl.py  (66 líneas)
│   │   │   │   │   │   │   └── _ssl_constants.py  (31 líneas)
│   │   │   │   │   │   │   └── _windows.py  (567 líneas)
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 urllib3
│   │   │   │   │   │   │   └── connection.py  (572 líneas)
│   │   │   │   │   │   │   └── connectionpool.py  (1140 líneas)
│   │   │   │   │   │   │   └── exceptions.py  (323 líneas)
│   │   │   │   │   │   │   └── fields.py  (274 líneas)
│   │   │   │   │   │   │   └── filepost.py  (98 líneas)
│   │   │   │   │   │   │   └── poolmanager.py  (540 líneas)
│   │   │   │   │   │   │   └── request.py  (191 líneas)
│   │   │   │   │   │   │   └── response.py  (879 líneas)
│   │   │   │   │   │   │   └── _collections.py  (355 líneas)
│   │   │   │   │   │   │   └── _version.py  (2 líneas)
│   │   │   │   │   │   │   📂 contrib
│   │   │   │   │   │   │   │   └── appengine.py  (314 líneas)
│   │   │   │   │   │   │   │   └── ntlmpool.py  (130 líneas)
│   │   │   │   │   │   │   │   └── pyopenssl.py  (518 líneas)
│   │   │   │   │   │   │   │   └── securetransport.py  (920 líneas)
│   │   │   │   │   │   │   │   └── socks.py  (216 líneas)
│   │   │   │   │   │   │   │   └── _appengine_environ.py  (36 líneas)
│   │   │   │   │   │   │   │   📂 _securetransport
│   │   │   │   │   │   │   │   │   └── bindings.py  (519 líneas)
│   │   │   │   │   │   │   │   │   └── low_level.py  (397 líneas)
│   │   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 packages
│   │   │   │   │   │   │   │   └── six.py  (1076 líneas)
│   │   │   │   │   │   │   │   📂 backports
│   │   │   │   │   │   │   │   │   └── makefile.py  (51 líneas)
│   │   │   │   │   │   │   │   │   └── weakref_finalize.py  (155 líneas)
│   │   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 util
│   │   │   │   │   │   │   │   └── connection.py  (149 líneas)
│   │   │   │   │   │   │   │   └── proxy.py  (57 líneas)
│   │   │   │   │   │   │   │   └── queue.py  (22 líneas)
│   │   │   │   │   │   │   │   └── request.py  (137 líneas)
│   │   │   │   │   │   │   │   └── response.py  (107 líneas)
│   │   │   │   │   │   │   │   └── retry.py  (622 líneas)
│   │   │   │   │   │   │   │   └── ssltransport.py  (221 líneas)
│   │   │   │   │   │   │   │   └── ssl_.py  (504 líneas)
│   │   │   │   │   │   │   │   └── ssl_match_hostname.py  (159 líneas)
│   │   │   │   │   │   │   │   └── timeout.py  (271 líneas)
│   │   │   │   │   │   │   │   └── url.py  (435 líneas)
│   │   │   │   │   │   │   │   └── wait.py  (152 líneas)
│   │   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   │   📂 __pycache__
│   │   │   │   │   📂 __pycache__
│   │   │   │   📂 pip-25.2.dist-info
│   │   │   │   │   📂 licenses
│   │   │   │   │   │   📂 src
│   │   │   │   │   │   │   📂 pip
│   │   │   │   │   │   │   │   📂 _vendor
│   │   │   │   │   │   │   │   │   📂 cachecontrol
│   │   │   │   │   │   │   │   │   📂 certifi
│   │   │   │   │   │   │   │   │   📂 dependency_groups
│   │   │   │   │   │   │   │   │   📂 distlib
│   │   │   │   │   │   │   │   │   📂 distro
│   │   │   │   │   │   │   │   │   📂 idna
│   │   │   │   │   │   │   │   │   📂 msgpack
│   │   │   │   │   │   │   │   │   📂 packaging
│   │   │   │   │   │   │   │   │   📂 pkg_resources
│   │   │   │   │   │   │   │   │   📂 platformdirs
│   │   │   │   │   │   │   │   │   📂 pygments
│   │   │   │   │   │   │   │   │   📂 pyproject_hooks
│   │   │   │   │   │   │   │   │   📂 requests
│   │   │   │   │   │   │   │   │   📂 resolvelib
│   │   │   │   │   │   │   │   │   📂 rich
│   │   │   │   │   │   │   │   │   📂 tomli
│   │   │   │   │   │   │   │   │   📂 tomli_w
│   │   │   │   │   │   │   │   │   📂 truststore
│   │   │   │   │   │   │   │   │   📂 urllib3
│   │   📂 Scripts
│   📂 vscode
```

## 📊 Módulos sin uso detectados
__init__, __initt__, __pip-runner__, _api, _cell_widths, _cmd, _collections, _compat, _dists, _elffile, _emoji_codes, _envs, _export_format, _extension, _fileno, _impl, _implementation, _in_process, _inspect, _internal_utils, _jaraco_text, _json, _lint_dependency_groups, _log_render, _loop, _macos, _mapping, _null_file, _openssl, _palettes, _parser, _pick, _pip_wrapper, _ratio, _spdx, _spinners, _ssl_constants, _stack, _structures, _timer, _tokenizer, _toml_compat, _version, _win32_console, _windows, _windows_renderer, _writer, abstract, align, analizar_iu, ansi, api, appengine, auditoria, auditoria_dao, auth, autocompletion, backup_db, bar, base_command, base_dao, bazaar, bindings, botones, build_env, build_tracker, candidate, candidates, cargar_tareas_sistema, cells, cliente_dao, clientes, clientes_controller, clientes_view, collector, color_triplet, columns, command_context, completion, configuracio_sistema, configuracionSistema_dao, connectionpool, constructors, containers, cookies, core, cortes_controller, cortes_mcp, cortes_view, crear_admin, criterion, dao_map, dashboard_view, db_connection, db_init, db_utils, debug, default_styles, detalle_presupuesto, detalle_presupuesto_controller, detalle_presupuesto_dao, detectar_import_view, diagnose, direct_url_helpers, download, editable_legacy, emoji, entrypoints, excel_generator, export_facturas, export_utils, factura_dao, facturas, facturas_controller, facturas_dao, facturas_view, fallback, fields, file_cache, file_proxy, filepost, filetypes, filewrapper, format_control, found_candidates, generar_README, glibc, hash_utils, help, helpers, heuristics, highlighter, hooks, index_command, installation_report, jupyter, layout_manager, lazy_wheel, live, live_render, lock, login_view, low_level, macos, main_parser, makefile, material_dao, materiales, materiales_controller, materiales_view, measure, mercurial, metadata, metadata_editable, metadata_legacy, misc, modeline, ntlmpool, package_data, package_finder, packaging, pager, palette, panel, panel_progreso, parser, pdf_generator, plugin, prepare, presupuesto_dao, presupuestos, presupuestos_controller, presupuestos_view, producto_dao, productos, productos_controller, productos_view, progreso_tareas, progress_bar, progress_bars, prompt, protocol, proveedor_dao, proveedores, proveedores_controller, proveedores_view, provider, providers, proxy, pylock, redis_cache, regexopt, region, reporter, reporters, reportes_view, req_command, req_dependency_group, req_file, req_install, req_set, req_uninstall, resolution, resolver, response, rule, scanner, scheme, scope, screen, scripts, search, search_scope, securetransport, seed_data, selection_prefs, serialize, settings, setuptools_build, show, sources, sphinxext, spinner, spinners, ssl_match_hostname, ssltransport, status, status_codes, structs, structures, style, styled, styles, subversion, table_scroll, tags, target_python, temp_dir, terminal_theme, themes, tree, uninstall, unix, unpacking, update_prices, updater, usuario_dao, usuarios, usuarios_controller, usuarios_view, validation, venta_dao, ventas, ventas_controller, ventas_view, versioncontrol, virtualenv, wheel, wheel_builder, wheel_editable, wheel_legacy, windows

## ✅ Tareas completadas
- Crear script `init_db.py`
- Crear DAO base
- Crear panel visual de progreso
- Precargar configuración por defecto
- Validaciones en formularios

## 🔧 Tareas pendientes
- Crear DAO para `Facturas` y `ConfiguracionSistema`
- Crear formularios visuales para `Facturas` y `ConfiguracionSistema`
- Registrar auditoría en cada acción
- Exportar facturas y ventas a CSV
- Agregar filtros visuales por módulo, estado y fecha

---

_Este archivo se actualiza automáticamente al ejecutar `scripts/generar_readme.py`_
