# Copyright 2022 Camptocamp SA
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html)

from odoo import models


class BusinessDocumentImport(models.AbstractModel):
    _inherit = "business.document.import"

    def _prepare_order_line_update_values(
        self, existing_line, iline, qty_precision, price_precision
    ):
        values = super()._prepare_order_line_update_values(
            existing_line, iline, qty_precision, price_precision
        )
        packaging_code = iline["product"].get("barcode")
        if packaging_code:
            product = existing_line.get("product")
            if product:
                packaging = product.packaging_ids.filtered(
                    lambda pack: pack.barcode == packaging_code
                )
                if packaging:
                    oline = existing_line.get("line")
                    # values["product_packaging"] = packaging.id
                    # values["product_packaging_qty"] = [
                    # oline.product_packaging_qty, iline["qty"]]
                    values["qty"] = [
                        oline.product_uom_qty,
                        packaging.qty * iline["qty"],
                    ]
        return values
