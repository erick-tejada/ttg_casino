# -*- coding: utf-8 -*-
"""18.0.1.3: la Variación/tolerancia de Mesas se reemplaza por la Diferencia de Drop.

Las vistas heredadas de la Auditoría de Mesas guardadas en la base usan campos que ya no existen
(mesa_variacion, mesa_fuera_tolerancia). Se borran antes de actualizar; el módulo las vuelve a crear.
"""


def migrate(cr, version):
    cr.execute("""
        DELETE FROM ir_ui_view WHERE id IN (
            SELECT res_id FROM ir_model_data
             WHERE module = 'ttg_casino' AND model = 'ir.ui.view'
               AND name IN ('cuadre_form_mesa_audit', 'view_cuadre_list_mesa_audit'))
    """)
    cr.execute("""
        DELETE FROM ir_model_data
         WHERE module = 'ttg_casino' AND model = 'ir.ui.view'
           AND name IN ('cuadre_form_mesa_audit', 'view_cuadre_list_mesa_audit')
    """)
