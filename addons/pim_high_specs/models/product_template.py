from odoo import models, fields, api

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    pim_template_id = fields.Many2one('pim.template', string="Technical Schema")
    technical_specs = fields.Json(string="Technical Specifications", default={})

    @api.onchange('pim_template_id')
    def _onchange_pim_template_id(self):
        """
        When a template is selected, we initialize the JSON keys.
        This is 'Senior' level UX: Don't make users guess the keys.
        """
        if self.pim_template_id:
            # We preserve existing data but add missing keys from the new template
            current_specs = self.technical_specs or {}
            for attr in self.pim_template_id.attribute_ids:
                key = attr.code or attr.name.lower().replace(' ', '_')
                if key not in current_specs:
                    current_specs[key] = False if attr.value_type == 'boolean' else ""
            self.technical_specs = current_specs