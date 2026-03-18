from odoo import http
from odoo.http import request
import json

class PimController(http.Controller):

    @http.route('/api/v1/product/<int:product_id>/specs', type='http', auth='public', methods=['GET'], csrf=False)
    def get_product_specs(self, product_id, **kw):
        product = request.env['product.template'].sudo().browse(product_id)
        if not product or not product.exists():
            data = {'error': 'Product not found'}
            return request.make_response(json.dumps(data), headers=[('Content-Type', 'application/json')])
        payload = {
            'product_id': product.id,
            'product_name': product.name,
            'template': product.pim_template_id.name or "No Template",
            'specs': product.technical_specs or {}
        }
        
        # We manually stringify and set the header to application/json
        return request.make_response(
            json.dumps(payload), 
            headers=[('Content-Type', 'application/json')]
        )
