from odoo import models

class StockPicking(models.Model):
    _name = 'stock.picking'
    _inherit = ['stock.picking', 'custom.report.mixin']

    def _get_preview_report_xml_id(self):
        """
        Smart Preview Routing:
        Jika operasinya 'outgoing' (Kirim ke Customer), buka layout Delivery Slip.
        Selain itu (Incoming/Internal), buka layout Picking Operation.
        """
        self.ensure_one()
        if self.picking_type_id.code == 'outgoing':
            return 'stock.action_report_delivery'
        return 'stock.action_report_picking'