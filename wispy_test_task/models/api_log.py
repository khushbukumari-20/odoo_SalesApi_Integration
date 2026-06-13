

from odoo import models, fields

class WispyAPILog(models.Model):
    _name = "wispy.api.log"
    _description = "Wispy API Log"

    sales_order_id = fields.Many2one('sale.order', string="Sales Order")
    payload_sent = fields.Text(string="Payload Sent")
    response_received = fields.Text(string="Response Received")
    status = fields.Char(string="Status")
