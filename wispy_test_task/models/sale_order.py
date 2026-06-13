
import requests
from odoo import models, fields, api

class SaleOrder(models.Model):
    _inherit = "sale.order"

    x_test_api_status = fields.Selection(
        [
            ('draft', 'Draft'),
            ('success', 'Success'),
            ('failed', 'Failed'),
        ],
        string="Test API Status",
        default='draft'
    )

    def action_test_api_call(self):
        self.ensure_one()
        payload = {
            "order": self.name or "",
            "amount": str(self.amount_total) or ""
        }
        try:
            response = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload)
            if response.status_code == 201:
                self.x_test_api_status = 'success'
                status = 'success'
            else:
                self.x_test_api_status = 'failed'
                status = 'failed'
        except Exception:
            self.x_test_api_status = 'failed'
            status = 'failed'

        # Create API log entry
        self.env['wispy.api.log'].create({
            'sales_order_id': self.id,
            'payload_sent': str(payload),
            'response_received': str(getattr(response, 'text', '')),
            'status': status})

    def action_view_api_logs(self):     # api log action
        self.ensure_one()
        return {
            'name': 'API Logs',
            'type': 'ir.actions.act_window',
            'res_model': 'wispy.api.log',
            'view_mode': 'tree,form',
            'domain': [('sales_order_id', '=', self.id)],
            'target': 'current',
        }